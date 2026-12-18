import logging
import threading
import time
import uuid

from concurrent.futures import ThreadPoolExecutor


class AnalysisJobError(Exception):
    """Raised when an analysis fails with a user-safe message."""


class AnalysisJobManager:
    def __init__(self, max_jobs=32, result_ttl_seconds=300):
        self._executor = ThreadPoolExecutor(
            max_workers=1,
            thread_name_prefix="see-vision",
        )
        self._lock = threading.Lock()
        self._jobs = {}
        self._active_job_id = None
        self._max_jobs = max_jobs
        self._result_ttl_seconds = result_ttl_seconds

    def is_busy(self):
        with self._lock:
            return self._active_job_id is not None

    def submit(self, work):
        with self._lock:
            if self._active_job_id is not None:
                return None

            self._prune_jobs()
            job_id = uuid.uuid4().hex
            self._active_job_id = job_id
            self._jobs[job_id] = {"task_id": job_id, "status": "pending"}
            try:
                self._executor.submit(self._run, job_id, work)
            except RuntimeError:
                self._active_job_id = None
                del self._jobs[job_id]
                raise
            return job_id

    def get(self, job_id):
        with self._lock:
            job = self._jobs.get(job_id)
            if job is None:
                return None
            result = {
                key: value
                for key, value in job.items()
                if key != "_finished_at"
            }
            if job["status"] in ("completed", "failed"):
                del self._jobs[job_id]
            return result

    def clear_if_idle(self, action):
        with self._lock:
            if self._active_job_id is not None:
                return False
            action()
            self._jobs.clear()
            return True

    def _prune_jobs(self):
        while len(self._jobs) >= self._max_jobs:
            completed_id = next(
                (
                    job_id
                    for job_id, job in self._jobs.items()
                    if job["status"] in ("completed", "failed")
                ),
                None,
            )
            if completed_id is None:
                return
            del self._jobs[completed_id]

    def _run(self, job_id, work):
        with self._lock:
            self._jobs[job_id]["status"] = "running"

        try:
            result = work()
        except AnalysisJobError as error:
            job = {
                "task_id": job_id,
                "status": "failed",
                "error": str(error),
            }
        except Exception:
            logging.exception("Background image analysis task failed")
            job = {
                "task_id": job_id,
                "status": "failed",
                "error": "Image analysis failed unexpectedly. Please try again.",
            }
        else:
            job = {"task_id": job_id, "status": "completed", "result": result}

        with self._lock:
            job["_finished_at"] = time.monotonic()
            self._jobs[job_id] = job
            self._active_job_id = None
        timer = threading.Timer(
            self._result_ttl_seconds,
            self._expire_job,
            args=(job_id,),
        )
        timer.daemon = True
        timer.start()

    def _expire_job(self, job_id):
        with self._lock:
            job = self._jobs.get(job_id)
            if (
                job is not None
                and job["status"] in ("completed", "failed")
                and time.monotonic() - job["_finished_at"] >= self._result_ttl_seconds
            ):
                del self._jobs[job_id]
