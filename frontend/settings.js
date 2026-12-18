"use strict";

const languageTags = { en: "en-US", te: "te-IN", hi: "hi-IN" };
const messages = {
  en: {
    skipLink: "Skip to settings",
    title: "Personalized settings",
    backToAssistant: "Back to assistant",
    profileHeading: "Local profile",
    profileName: "Profile name (optional)",
    saveProfile: "Save profile",
    profileSaved: "Local profile saved. Future history will be linked to it.",
    profileCleared: "Local profile removed. Existing history was retained.",
    profileFailed: "The local profile could not be loaded or saved.",
    languageHeading: "Language and speech",
    interfaceLanguage: "Interface language",
    speechLanguage: "Speech language",
    speechVoice: "Speech voice",
    systemVoice: "System voice for selected language",
    speechRate: "Speech speed",
    automaticSpeech: "Speak answers automatically",
    ocrLanguage: "OCR language",
    testVoice: "Test selected voice",
    accessibilityHeading: "Display and accessibility",
    fontSize: "Text size",
    highContrast: "High contrast mode",
    spokenConfirmations: "Brief action confirmations",
    analysisHeading: "Analysis preferences",
    analysisInterval: "Minimum interval between AI image analyses",
    captureResolution: "Maximum captured image dimension",
    captureResolutionNote: "Lower resolutions upload less image data but can make small objects and text harder to identify. 1280 px is the quality-preserving default.",
    noInterval: "No additional delay",
    seconds5: "5 seconds",
    seconds15: "15 seconds",
    seconds30: "30 seconds",
    seconds60: "60 seconds",
    objectConfidence: "Object detection confidence threshold",
    privacyHeading: "Privacy",
    cameraProcessing: "Allow camera preview and local image analysis",
    saveHistory: "Save analysis text in this device's database",
    saveSettings: "Save settings",
    resetSettings: "Reset settings",
    historyHeading: "Saved analysis history",
    clearHistory: "Clear history",
    deleteData: "Delete Saved Data",
    loading: "Loading settings from the local database…",
    settingsSaved: "Settings saved on this device.",
    settingsReset: "Settings reset. Saved history was not deleted.",
    settingsFailed: "Settings could not be loaded or saved. Check the local database and try again.",
    historyEmpty: "No saved analysis history.",
    historyCleared: "Saved analysis history cleared.",
    dataDeleteConfirm: "Delete saved analysis history and reset all preferences on this device? Captured images are not stored by the app.",
    dataDeleted: "Saved analysis history deleted and preferences reset.",
    historyFailed: "Saved analysis history could not be loaded or cleared.",
    historyDisabled: "Analysis history saving is off. Existing saved entries remain until cleared.",
    voiceUnavailable: "No matching browser voice is available; the system voice will be used when possible.",
    voiceSavedUnavailable: "The previously selected voice is unavailable. Choose a new voice or use the system default.",
    voiceTestUnavailable: "Speech output is not available in this browser.",
    voiceTest: "This is a speech test for Project SEE.",
    resetConfirm: "Reset all preferences to their defaults? Saved history will remain.",
    clearConfirm: "Delete all saved analysis text from this device? Images are not stored.",
    question: "Question",
    answer: "Answer",
    historyKindVision: "Image question",
    historyKindOcr: "Text recognition",
    historyKindObjects: "Visible object identification",
    historyKindScene: "Scene description",
  },
  te: {
    skipLink: "సెట్టింగ్‌లకు వెళ్లండి",
    title: "వ్యక్తిగత సెట్టింగ్‌లు",
    backToAssistant: "సహాయకుడికి తిరిగి వెళ్లండి",
    profileHeading: "స్థానిక ప్రొఫైల్",
    profileName: "ప్రొఫైల్ పేరు (ఐచ్ఛికం)",
    saveProfile: "ప్రొఫైల్‌ను సేవ్ చేయండి",
    profileSaved: "స్థానిక ప్రొఫైల్ సేవ్ అయింది. తదుపరి చరిత్ర దీనికి అనుసంధానమవుతుంది.",
    profileCleared: "స్థానిక ప్రొఫైల్ తొలగించబడింది. ఉన్న చరిత్ర అలాగే ఉంది.",
    profileFailed: "స్థానిక ప్రొఫైల్‌ను లోడ్ చేయలేకపోయాము లేదా సేవ్ చేయలేకపోయాము.",
    languageHeading: "భాష మరియు వాక్కు",
    interfaceLanguage: "ఇంటర్‌ఫేస్ భాష",
    speechLanguage: "వాక్కు భాష",
    speechVoice: "వాక్కు స్వరం",
    systemVoice: "ఎంచుకున్న భాషకు సిస్టమ్ స్వరం",
    speechRate: "వాక్కు వేగం",
    automaticSpeech: "సమాధానాలను స్వయంచాలకంగా వినిపించండి",
    ocrLanguage: "OCR భాష",
    testVoice: "ఎంచుకున్న స్వరాన్ని పరీక్షించండి",
    accessibilityHeading: "ప్రదర్శన మరియు ప్రాప్యత",
    fontSize: "అక్షరాల పరిమాణం",
    highContrast: "అధిక కాంట్రాస్ట్ మోడ్",
    spokenConfirmations: "చర్యల చిన్న ధృవీకరణలు",
    analysisHeading: "విశ్లేషణ ఎంపికలు",
    analysisInterval: "AI చిత్ర విశ్లేషణల మధ్య కనిష్ఠ విరామం",
    captureResolution: "చిత్రం యొక్క గరిష్ఠ పరిమాణం",
    captureResolutionNote: "తక్కువ రిజల్యూషన్‌లో తక్కువ చిత్ర డేటా పంపబడుతుంది; చిన్న వస్తువులు మరియు వచనం గుర్తించడం కష్టమవచ్చు. 1280 px నాణ్యతను కాపాడే డిఫాల్ట్.",
    noInterval: "అదనపు ఆలస్యం లేదు",
    seconds5: "5 సెకన్లు",
    seconds15: "15 సెకన్లు",
    seconds30: "30 సెకన్లు",
    seconds60: "60 సెకన్లు",
    objectConfidence: "వస్తువు గుర్తింపు నమ్మక పరిమితి",
    privacyHeading: "గోప్యత",
    cameraProcessing: "కెమెరా ప్రివ్యూ మరియు స్థానిక చిత్ర విశ్లేషణను అనుమతించండి",
    saveHistory: "ఈ పరికరపు డేటాబేస్‌లో విశ్లేషణ వచనాన్ని సేవ్ చేయండి",
    saveSettings: "సెట్టింగ్‌లను సేవ్ చేయండి",
    resetSettings: "సెట్టింగ్‌లను రీసెట్ చేయండి",
    historyHeading: "సేవ్ చేసిన విశ్లేషణ చరిత్ర",
    clearHistory: "చరిత్రను తొలగించండి",
    deleteData: "సేవ్ చేసిన డేటాను తొలగించండి",
    loading: "స్థానిక డేటాబేస్ నుండి సెట్టింగ్‌లు లోడ్ అవుతున్నాయి…",
    settingsSaved: "సెట్టింగ్‌లు ఈ పరికరంలో సేవ్ అయ్యాయి.",
    settingsReset: "సెట్టింగ్‌లు రీసెట్ అయ్యాయి. సేవ్ చేసిన చరిత్ర తొలగించబడలేదు.",
    settingsFailed: "సెట్టింగ్‌లను లోడ్ చేయలేకపోయాము లేదా సేవ్ చేయలేకపోయాము. స్థానిక డేటాబేస్‌ను తనిఖీ చేసి మళ్లీ ప్రయత్నించండి.",
    historyEmpty: "సేవ్ చేసిన విశ్లేషణ చరిత్ర లేదు.",
    historyCleared: "సేవ్ చేసిన విశ్లేషణ చరిత్ర తొలగించబడింది.",
    dataDeleteConfirm: "ఈ పరికరంలోని సేవ్ చేసిన విశ్లేషణ చరిత్రను తొలగించి అన్ని ఎంపికలను రీసెట్ చేయాలా? తీసిన చిత్రాలు యాప్‌లో నిల్వ చేయబడవు.",
    dataDeleted: "సేవ్ చేసిన విశ్లేషణ చరిత్ర తొలగించబడింది మరియు ఎంపికలు రీసెట్ అయ్యాయి.",
    historyFailed: "సేవ్ చేసిన విశ్లేషణ చరిత్రను లోడ్ చేయలేకపోయాము లేదా తొలగించలేకపోయాము.",
    historyDisabled: "విశ్లేషణ చరిత్ర సేవ్ చేయడం ఆఫ్‌లో ఉంది. ఉన్న ఎంట్రీలను తొలగించే వరకు అవి ఉంటాయి.",
    voiceUnavailable: "ఈ భాషకు సరిపోయే బ్రౌజర్ స్వరం అందుబాటులో లేదు; సాధ్యమైతే సిస్టమ్ స్వరం ఉపయోగించబడుతుంది.",
    voiceSavedUnavailable: "మునుపు ఎంచుకున్న స్వరం అందుబాటులో లేదు. కొత్త స్వరాన్ని ఎంచుకోండి లేదా సిస్టమ్ డిఫాల్ట్ ఉపయోగించండి.",
    voiceTestUnavailable: "ఈ బ్రౌజర్‌లో వాక్కు అవుట్‌పుట్ అందుబాటులో లేదు.",
    voiceTest: "ఇది Project SEE కోసం వాక్కు పరీక్ష.",
    resetConfirm: "అన్ని ఎంపికలను డిఫాల్ట్‌లకు రీసెట్ చేయాలా? సేవ్ చేసిన చరిత్ర అలాగే ఉంటుంది.",
    clearConfirm: "ఈ పరికరంలోని సేవ్ చేసిన విశ్లేషణ వచనాన్ని తొలగించాలా? చిత్రాలు సేవ్ చేయబడవు.",
    question: "ప్రశ్న",
    answer: "సమాధానం",
    historyKindVision: "చిత్ర ప్రశ్న",
    historyKindOcr: "వచన గుర్తింపు",
    historyKindObjects: "కనిపించే వస్తువుల గుర్తింపు",
    historyKindScene: "దృశ్య వివరణ",
  },
  hi: {
    skipLink: "सेटिंग्स पर जाएँ",
    title: "व्यक्तिगत सेटिंग्स",
    backToAssistant: "सहायक पर वापस जाएँ",
    profileHeading: "स्थानीय प्रोफ़ाइल",
    profileName: "प्रोफ़ाइल नाम (वैकल्पिक)",
    saveProfile: "प्रोफ़ाइल सहेजें",
    profileSaved: "स्थानीय प्रोफ़ाइल सहेजी गई। आगे का इतिहास इससे जुड़ा रहेगा।",
    profileCleared: "स्थानीय प्रोफ़ाइल हटा दी गई। पुराना इतिहास बना रहेगा।",
    profileFailed: "स्थानीय प्रोफ़ाइल लोड या सहेजी नहीं जा सकी।",
    languageHeading: "भाषा और वाणी",
    interfaceLanguage: "इंटरफ़ेस भाषा",
    speechLanguage: "बोलने की भाषा",
    speechVoice: "आवाज़",
    systemVoice: "चुनी हुई भाषा के लिए सिस्टम आवाज़",
    speechRate: "बोलने की गति",
    automaticSpeech: "उत्तर अपने-आप बोलें",
    ocrLanguage: "OCR भाषा",
    testVoice: "चुनी हुई आवाज़ जाँचें",
    accessibilityHeading: "दृश्य और पहुँच",
    fontSize: "अक्षर का आकार",
    highContrast: "हाई-कॉन्ट्रास्ट मोड",
    spokenConfirmations: "कार्रवाई की छोटी पुष्टि",
    analysisHeading: "विश्लेषण प्राथमिकताएँ",
    analysisInterval: "AI छवि विश्लेषणों के बीच न्यूनतम अंतराल",
    captureResolution: "कैप्चर की गई छवि का अधिकतम आकार",
    captureResolutionNote: "कम रिज़ॉल्यूशन में कम छवि डेटा भेजा जाता है, लेकिन छोटी वस्तुओं और टेक्स्ट की पहचान कठिन हो सकती है। 1280 px गुणवत्ता बनाए रखने वाला डिफ़ॉल्ट है।",
    noInterval: "कोई अतिरिक्त विलंब नहीं",
    seconds5: "5 सेकंड",
    seconds15: "15 सेकंड",
    seconds30: "30 सेकंड",
    seconds60: "60 सेकंड",
    objectConfidence: "वस्तु पहचान विश्वास सीमा",
    privacyHeading: "गोपनीयता",
    cameraProcessing: "कैमरा पूर्वावलोकन और स्थानीय छवि विश्लेषण की अनुमति दें",
    saveHistory: "इस डिवाइस के डेटाबेस में विश्लेषण टेक्स्ट सहेजें",
    saveSettings: "सेटिंग्स सहेजें",
    resetSettings: "सेटिंग्स रीसेट करें",
    historyHeading: "सहेजा गया विश्लेषण इतिहास",
    clearHistory: "इतिहास मिटाएँ",
    deleteData: "सहेजा गया डेटा मिटाएँ",
    loading: "स्थानीय डेटाबेस से सेटिंग्स लोड हो रही हैं…",
    settingsSaved: "सेटिंग्स इस डिवाइस पर सहेजी गईं।",
    settingsReset: "सेटिंग्स रीसेट हुईं। सहेजा गया इतिहास नहीं मिटाया गया।",
    settingsFailed: "सेटिंग्स लोड या सहेजी नहीं जा सकीं। स्थानीय डेटाबेस जाँचें और फिर कोशिश करें।",
    historyEmpty: "कोई सहेजा गया विश्लेषण इतिहास नहीं है।",
    historyCleared: "सहेजा गया विश्लेषण इतिहास मिटा दिया गया।",
    dataDeleteConfirm: "सहेजा गया विश्लेषण इतिहास मिटाकर इस डिवाइस की सभी प्राथमिकताएँ रीसेट करें? कैप्चर की गई छवियाँ ऐप में संग्रहीत नहीं हैं।",
    dataDeleted: "सहेजा गया विश्लेषण इतिहास मिटाया गया और प्राथमिकताएँ रीसेट हुईं।",
    historyFailed: "सहेजा गया विश्लेषण इतिहास लोड या मिटाया नहीं जा सका।",
    historyDisabled: "विश्लेषण इतिहास सहेजना बंद है। पुराने रिकॉर्ड मिटाने तक बने रहेंगे।",
    voiceUnavailable: "इस भाषा की ब्राउज़र आवाज़ उपलब्ध नहीं है; संभव होने पर सिस्टम आवाज़ उपयोग होगी।",
    voiceSavedUnavailable: "पहले चुनी गई आवाज़ उपलब्ध नहीं है। नई आवाज़ चुनें या सिस्टम डिफ़ॉल्ट उपयोग करें।",
    voiceTestUnavailable: "इस ब्राउज़र में वाणी आउटपुट उपलब्ध नहीं है।",
    voiceTest: "यह Project SEE के लिए वाणी परीक्षण है।",
    resetConfirm: "सभी प्राथमिकताएँ डिफ़ॉल्ट पर रीसेट करें? सहेजा गया इतिहास बना रहेगा।",
    clearConfirm: "इस डिवाइस से सहेजा गया विश्लेषण टेक्स्ट मिटाएँ? छवियाँ सहेजी नहीं जातीं।",
    question: "प्रश्न",
    answer: "उत्तर",
    historyKindVision: "छवि संबंधी प्रश्न",
    historyKindOcr: "टेक्स्ट पहचान",
    historyKindObjects: "दिखाई देने वाली वस्तुओं की पहचान",
    historyKindScene: "दृश्य का वर्णन",
  },
};

const form = document.getElementById("settings-form");
const interfaceLanguage = document.getElementById("interface-language");
const speechLanguage = document.getElementById("speech-language");
const speechVoice = document.getElementById("speech-voice");
const speechRate = document.getElementById("speech-rate");
const speechRateValue = document.getElementById("speech-rate-value");
const automaticSpeech = document.getElementById("automatic-speech");
const ocrLanguage = document.getElementById("ocr-language");
const fontSize = document.getElementById("font-size");
const highContrast = document.getElementById("high-contrast");
const spokenConfirmations = document.getElementById("spoken-confirmations");
const analysisInterval = document.getElementById("analysis-interval");
const captureResolution = document.getElementById("capture-resolution");
const objectConfidence = document.getElementById("object-confidence");
const objectConfidenceValue = document.getElementById("object-confidence-value");
const cameraProcessing = document.getElementById("camera-processing");
const saveHistory = document.getElementById("save-history");
const profileUsername = document.getElementById("profile-username");
const saveProfileButton = document.getElementById("save-profile");
const profileStatus = document.getElementById("profile-status");
const saveButton = document.getElementById("save-settings");
const resetButton = document.getElementById("reset-settings");
const clearHistoryButton = document.getElementById("clear-history");
const deleteDataButton = document.getElementById("delete-data");
const settingsStatus = document.getElementById("settings-status");
const historyStatus = document.getElementById("history-status");
const historyList = document.getElementById("analysis-history");
const voiceStatus = document.getElementById("voice-status");
let selectedVoiceUri = "";
let savedHistory = [];

function t(key) {
  const language = messages[interfaceLanguage.value] || messages.en;
  return language[key] || messages.en[key] || key;
}

function translatePage() {
  const language = interfaceLanguage.value;
  document.documentElement.lang = languageTags[language];
  document.querySelectorAll("[data-i18n]").forEach((element) => {
    const key = element.dataset.i18n;
    element.textContent = t(key);
  });
  document.title = `${t("title")} — Project SEE`;
  updateVoiceStatus();
  renderHistory(savedHistory);
}

function setAccessibilityAppearance() {
  document.documentElement.style.setProperty("--base-font-size", `${fontSize.value}px`);
  document.documentElement.dataset.highContrast = String(highContrast.checked);
}

function readFormSettings() {
  return {
    interface_language: interfaceLanguage.value,
    speech_language: speechLanguage.value,
    ocr_language: ocrLanguage.value,
    font_size: Number(fontSize.value),
    high_contrast: highContrast.checked,
    spoken_confirmations: spokenConfirmations.checked,
    speech_voice_uri: speechVoice.value,
    speech_rate: Number(speechRate.value),
    automatic_speech_output: automaticSpeech.checked,
    object_detection_confidence: Number(objectConfidence.value),
    ai_analysis_interval_seconds: Number(analysisInterval.value),
    capture_max_dimension: Number(captureResolution.value),
    camera_processing_enabled: cameraProcessing.checked,
    save_analysis_history: saveHistory.checked,
  };
}

function populateSettings(settings) {
  interfaceLanguage.value = settings.interface_language;
  speechLanguage.value = settings.speech_language;
  ocrLanguage.value = settings.ocr_language;
  fontSize.value = String(settings.font_size);
  highContrast.checked = settings.high_contrast;
  spokenConfirmations.checked = settings.spoken_confirmations;
  selectedVoiceUri = settings.speech_voice_uri;
  speechRate.value = String(settings.speech_rate);
  automaticSpeech.checked = settings.automatic_speech_output;
  objectConfidence.value = String(settings.object_detection_confidence);
  analysisInterval.value = String(settings.ai_analysis_interval_seconds);
  captureResolution.value = String(settings.capture_max_dimension);
  cameraProcessing.checked = settings.camera_processing_enabled;
  saveHistory.checked = settings.save_analysis_history;
  updateRangeOutputs();
  setAccessibilityAppearance();
  translatePage();
  populateVoices();
}

function updateRangeOutputs() {
  speechRateValue.value = `${Number(speechRate.value).toFixed(1)}×`;
  objectConfidenceValue.value = Number(objectConfidence.value).toFixed(2);
}

function availableVoices() {
  return "speechSynthesis" in window
    ? window.speechSynthesis.getVoices()
    : [];
}

function populateVoices() {
  const voices = availableVoices();
  const language = speechLanguage.value;
  const available = voices.filter((voice) =>
    voice.lang.toLowerCase().split("-")[0] === language
  );
  speechVoice.replaceChildren();
  const defaultOption = document.createElement("option");
  defaultOption.value = "";
  defaultOption.textContent = t("systemVoice");
  speechVoice.append(defaultOption);
  available.forEach((voice) => {
    const option = document.createElement("option");
    option.value = voice.voiceURI;
    option.textContent = `${voice.name} (${voice.lang})`;
    speechVoice.append(option);
  });
  if (available.some((voice) => voice.voiceURI === selectedVoiceUri)) {
    speechVoice.value = selectedVoiceUri;
  } else {
    speechVoice.value = "";
  }
  updateVoiceStatus();
}

function updateVoiceStatus() {
  const voices = availableVoices();
  if (!("speechSynthesis" in window)) {
    voiceStatus.textContent = t("voiceTestUnavailable");
    return;
  }
  const matching = voices.filter((voice) =>
    voice.lang.toLowerCase().split("-")[0] === speechLanguage.value
  );
  if (selectedVoiceUri && !voices.some((voice) => voice.voiceURI === selectedVoiceUri)) {
    voiceStatus.textContent = t("voiceSavedUnavailable");
  } else if (!matching.length) {
    voiceStatus.textContent = t("voiceUnavailable");
  } else {
    voiceStatus.textContent = "";
  }
  voiceStatus.lang = languageTags[interfaceLanguage.value];
}

function renderHistory(entries) {
  historyList.replaceChildren();
  if (!entries.length) {
    historyStatus.textContent = t("historyEmpty");
    clearHistoryButton.disabled = true;
    return;
  }
  historyStatus.textContent = saveHistory.checked ? "" : t("historyDisabled");
  clearHistoryButton.disabled = false;
  entries.forEach((entry) => {
    const item = document.createElement("li");
    const kind = document.createElement("p");
    kind.className = "history-kind";
    const historyKind = {
      ocr: "historyKindOcr",
      object_detection: "historyKindObjects",
      scene_description: "historyKindScene",
    }[entry.analysis_type || entry.kind] || "historyKindVision";
    kind.textContent = t(historyKind);
    const time = document.createElement("time");
    time.dateTime = entry.created_at;
    time.textContent = new Date(entry.created_at).toLocaleString(languageTags[interfaceLanguage.value]);
    const questionHeading = document.createElement("h3");
    questionHeading.textContent = t("question");
    const question = document.createElement("p");
    question.textContent = entry.question;
    const answerHeading = document.createElement("h3");
    answerHeading.textContent = t("answer");
    const answer = document.createElement("p");
    answer.textContent = entry.answer;
    item.append(kind, time, questionHeading, question, answerHeading, answer);
    historyList.append(item);
  });
}

async function requestJson(url, options = {}) {
  const response = await fetch(url, {
    cache: "no-store",
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options,
  });
  let result;
  try {
    result = await response.json();
  } catch (error) {
    throw new Error("The local server returned an invalid response.");
  }
  if (!response.ok) {
    throw new Error(result.error || `The request failed (HTTP ${response.status}).`);
  }
  return result;
}

async function loadHistory() {
  try {
    const result = await requestJson("/api/history");
    savedHistory = result.history;
    renderHistory(savedHistory);
  } catch (error) {
    historyStatus.textContent = t("historyFailed");
    historyStatus.lang = "en";
  }
}

async function loadProfile() {
  try {
    const result = await requestJson("/api/profile");
    profileUsername.value = result.profile ? result.profile.username : "";
    saveProfileButton.disabled = false;
  } catch (error) {
    profileStatus.textContent = error.message || t("profileFailed");
    profileStatus.lang = "en";
  }
}

async function saveProfile() {
  saveProfileButton.disabled = true;
  try {
    const result = await requestJson("/api/profile", {
      method: "PUT",
      body: JSON.stringify({ username: profileUsername.value }),
    });
    profileUsername.value = result.profile ? result.profile.username : "";
    profileStatus.textContent = t(result.profile ? "profileSaved" : "profileCleared");
    profileStatus.lang = languageTags[interfaceLanguage.value];
  } catch (error) {
    profileStatus.textContent = error.message || t("profileFailed");
    profileStatus.lang = "en";
  } finally {
    saveProfileButton.disabled = false;
  }
}

async function saveSettings(event) {
  event.preventDefault();
  saveButton.disabled = true;
  try {
    const settings = await requestJson("/api/settings", {
      method: "PUT",
      body: JSON.stringify(readFormSettings()),
    });
    selectedVoiceUri = settings.speech_voice_uri;
    populateVoices();
    settingsStatus.textContent = t("settingsSaved");
    settingsStatus.lang = languageTags[interfaceLanguage.value];
    renderHistory(savedHistory);
  } catch (error) {
    settingsStatus.textContent = error.message || t("settingsFailed");
    settingsStatus.lang = "en";
  } finally {
    saveButton.disabled = false;
  }
}

async function resetSettings() {
  if (!window.confirm(t("resetConfirm"))) {
    return;
  }
  resetButton.disabled = true;
  try {
    const settings = await requestJson("/api/settings/reset", { method: "POST" });
    populateSettings(settings);
    settingsStatus.textContent = t("settingsReset");
    settingsStatus.lang = languageTags[interfaceLanguage.value];
  } catch (error) {
    settingsStatus.textContent = error.message || t("settingsFailed");
    settingsStatus.lang = "en";
  } finally {
    resetButton.disabled = false;
  }
}

async function clearHistory() {
  if (!window.confirm(t("clearConfirm"))) {
    return;
  }
  clearHistoryButton.disabled = true;
  try {
    await requestJson("/api/history", { method: "DELETE" });
    savedHistory = [];
    renderHistory(savedHistory);
    historyStatus.textContent = t("historyCleared");
    historyStatus.lang = languageTags[interfaceLanguage.value];
  } catch (error) {
    historyStatus.textContent = error.message || t("historyFailed");
    historyStatus.lang = "en";
    clearHistoryButton.disabled = false;
  }
}

async function deleteSavedData() {
  if (!window.confirm(t("dataDeleteConfirm"))) {
    return;
  }
  deleteDataButton.disabled = true;
  clearHistoryButton.disabled = true;
  try {
    const result = await requestJson("/api/data", { method: "DELETE" });
    savedHistory = [];
    populateSettings(result.settings);
    profileUsername.value = "";
    profileStatus.textContent = "";
    settingsStatus.textContent = t("dataDeleted");
    settingsStatus.lang = languageTags[interfaceLanguage.value];
    historyStatus.textContent = t("historyEmpty");
    historyStatus.lang = languageTags[interfaceLanguage.value];
  } catch (error) {
    settingsStatus.textContent = error.message || t("settingsFailed");
    settingsStatus.lang = "en";
  } finally {
    deleteDataButton.disabled = false;
  }
}

function testSelectedVoice() {
  if (!("speechSynthesis" in window)) {
    voiceStatus.textContent = t("voiceTestUnavailable");
    return;
  }
  const voices = availableVoices();
  const chosenVoice = voices.find((voice) => voice.voiceURI === speechVoice.value)
    || voices.find((voice) =>
      voice.lang.toLowerCase().split("-")[0] === speechLanguage.value
    );
  const utterance = new SpeechSynthesisUtterance(t("voiceTest"));
  utterance.lang = chosenVoice ? chosenVoice.lang : languageTags[speechLanguage.value];
  utterance.rate = Number(speechRate.value);
  if (chosenVoice) {
    utterance.voice = chosenVoice;
  }
  window.speechSynthesis.cancel();
  window.speechSynthesis.speak(utterance);
}

form.addEventListener("submit", saveSettings);
saveProfileButton.addEventListener("click", saveProfile);
resetButton.addEventListener("click", resetSettings);
clearHistoryButton.addEventListener("click", clearHistory);
deleteDataButton.addEventListener("click", deleteSavedData);
speechLanguage.addEventListener("change", () => {
  selectedVoiceUri = "";
  populateVoices();
});
speechVoice.addEventListener("change", () => {
  selectedVoiceUri = speechVoice.value;
});
speechRate.addEventListener("input", updateRangeOutputs);
objectConfidence.addEventListener("input", updateRangeOutputs);
interfaceLanguage.addEventListener("change", translatePage);
fontSize.addEventListener("change", setAccessibilityAppearance);
highContrast.addEventListener("change", setAccessibilityAppearance);
document.getElementById("test-voice").addEventListener("click", testSelectedVoice);
document.getElementById("analysis-interval").addEventListener("change", () => {
  settingsStatus.textContent = "";
});
document.getElementById("save-history").addEventListener("change", () => {
  renderHistory(savedHistory);
});
if ("speechSynthesis" in window) {
  window.speechSynthesis.addEventListener("voiceschanged", populateVoices);
}

async function initializeSettingsPage() {
  settingsStatus.textContent = t("loading");
  try {
    const settings = await requestJson("/api/settings");
    populateSettings(settings);
    deleteDataButton.disabled = false;
    await Promise.all([loadHistory(), loadProfile()]);
    settingsStatus.textContent = "";
  } catch (error) {
    settingsStatus.textContent = error.message || t("settingsFailed");
    settingsStatus.lang = "en";
    saveButton.disabled = true;
    resetButton.disabled = true;
    clearHistoryButton.disabled = true;
    deleteDataButton.disabled = true;
  }
}

initializeSettingsPage();
