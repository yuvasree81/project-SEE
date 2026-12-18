"use strict";

const translations = {
  en: {
    skipLink: "Skip to main content",
    dashboardNav: "Dashboard",
    visionNav: "Vision",
    voiceNav: "Voice output",
    historyNav: "History",
    safetyNav: "Safety information",
    settings: "Settings",
    openSettings: "Open all personalized settings",
    interfaceLanguage: "Interface and AI response language",
    speechLanguage: "Preferred speech language",
    ocrLanguage: "Text recognition language (Tesseract)",
    fontSize: "Text size",
    highContrast: "High contrast mode",
    spokenConfirmations: "Speak brief action confirmations",
    keyboardShortcuts: "Keyboard shortcuts",
    shortcutStart: "Start or pause assistant/camera",
    shortcutRead: "Read text from captured image",
    shortcutRepeat: "Repeat last speech",
    shortcutHint: "Shortcuts do not run while typing in a text field.",
    quickControl: "Quick control",
    startAssistant: "Start Assistant",
    pauseAssistant: "Pause Assistant",
    launchHelp: "Starts the camera for a still image. Pause to stop camera access.",
    assistantStarted: "Assistant started. Capture an image to continue.",
    assistantPaused: "Assistant paused. Camera access has stopped.",
    imageCaptureConfirmation: "Image captured.",
    cameraStarted: "Camera started.",
    cameraStopped: "Camera stopped.",
    cameraAlreadyOn: "The camera is already on.",
    shortcutNeedImage: "Capture an image before reading text.",
    contextCleared: "Image and conversation cleared.",
    speechStopped: "Speech stopped.",
    fontDefault: "Default (18 px)",
    fontLarge: "Large (20 px)",
    fontLarger: "Larger (24 px)",
    fontLargest: "Largest (28 px)",
    settingsNote: "Preferences are saved in this device's local SQLite database. Safety, consent, service-failure, and movement-limitation messages remain in English until human-reviewed translations are available. AI answer translations can be inaccurate. Text recognition uses the selected Tesseract language data.",
    speechAndOcrNote: "AI answers use the preferred speech language. OCR text is not translated and is spoken using the selected OCR language when a matching voice exists.",
    cameraControls: "Camera controls",
    retake: "Retake image",
    snapshotAlt: "Captured image for the current conversation",
    conversationLabel: "Conversation about the current captured image",
    cameraInput: "CAMERA INPUT",
    camera: "Camera",
    startCamera: "Start camera",
    stopCamera: "Stop camera",
    cameraOn: "Camera is on",
    cameraReady: "Camera ready",
    cameraNeedsCheck: "Not checked — start camera to test access",
    available: "Available",
    unavailable: "Unavailable",
    ready: "Ready: {model}",
    notInstalled: "Not installed: {model}",
    serverAvailable: "Available",
    serverStatusUnavailable: "Unavailable",
    databaseStatus: "Local database",
    databaseConnected: "Connected",
    databaseUnavailable: "Unavailable",
    localAssistant: "LOCAL VISION ASSISTANT",
    assistantTitle: "Ask about a captured image",
    assistantIntro: "Capture a still image, then ask a question, identify visible objects, describe the scene, or request text reading. Nothing is sent for analysis until you submit a request and agree below. Analysis uses local services on this device. The captured image is never saved by this app.",
    capture: "Capture current image",
    clearContext: "Clear image and conversation",
    readText: "Read text from image",
    snapshotLabel: "Image used for this conversation",
    questionLabel: "Your question about this image",
    questionPlaceholder: "For example: What is in front of me?",
    ask: "Ask about image",
    repeatAnswer: "Repeat last answer",
    stopSpeaking: "Stop speaking",
    serviceStatus: "SERVICE STATUS",
    serviceTitle: "What this prototype can do",
    cameraPreview: "Web camera preview",
    projectServer: "Project SEE server",
    visionModel: "Local vision model",
    ocrEngine: "Tesseract OCR",
    questions: "Object/scene questions",
    imageAnswers: "Image-question answers",
    audio: "AUDIO",
    speechTitle: "Spoken messages",
    repeatMessage: "Repeat last message",
    objectServiceName: "Local object identification",
    objectReady: "Ready ({model}; image positions only)",
    objectUnavailable: "Unavailable — local vision model is not ready",
    identifyObjects: "Identify visible objects",
    describeScene: "Describe this scene",
    voiceCommandsHeading: "Voice commands (push-to-talk)",
    voiceCommandButton: "Listen for one command",
    stopListening: "Stop listening",
    voiceCommandUnsupported: "Voice commands are not supported in this browser.",
    voiceCommandConsentRequired: "Check microphone consent before listening.",
    voiceCommandListening: "Listening for one command…",
    voiceCommandStopped: "Voice command listening stopped.",
    voiceCommandNoSpeech: "No speech was recognized. Try again.",
    voiceCommandDenied: "Microphone permission was denied. Allow it in your browser settings, then try again.",
    voiceCommandNoMicrophone: "No microphone was found. Connect a microphone and try again.",
    voiceCommandError: "The browser could not recognize that voice command.",
    voiceCommandNotUnderstood: "That command was not recognized. Try one of the examples in the project instructions.",
    voiceCommandHeard: "Heard: {command}",
    voiceCommandNeedCamera: "Start the camera before asking about the scene.",
    voiceCommandNeedImageConsent: "Check the image-processing consent box before requesting analysis.",
    cameraOff: "Camera is off",
    cameraStarting: "Starting camera…",
    cameraActiveStatus: "Camera active",
    cameraError: "Camera error",
    cameraPermissionDenied: "Camera permission was denied. Allow camera access for this site in your browser settings, then try again.",
    cameraNotFound: "No camera was found. Connect a camera and try again.",
    cameraInUse: "The camera could not be opened. It may be in use by another application; close that application and retry.",
    cameraConstraint: "The requested camera mode is not supported. Check that the camera is connected and try again.",
    cameraSecureContext: "Camera access requires localhost or a secure HTTPS connection. Open Project SEE at http://127.0.0.1:5000.",
    cameraInterrupted: "Camera startup was interrupted. Try starting it again.",
    cameraEnded: "The camera stopped unexpectedly. Check the camera connection and start it again.",
    cameraFailed: "The browser could not start the camera. Check browser permission and camera availability.",
    cameraPreviewOff: "Camera preview is off.",
    cameraStartPrompt: "Start the camera when you are ready. Your browser may ask for permission.",
    cameraActive: "Camera preview is on this device. Capture a still image before asking a question or reading text.",
    imageCaptured: "Image captured. The image remains in this page unless you agree and submit an image question, object/scene request, or text-reading request.",
    cameraUnavailable: "Camera unavailable. Check your browser permission and camera connection.",
    captureNotReady: "The camera is not ready yet. Start the camera and wait for its preview.",
    captureFailed: "Could not capture an image in this browser.",
    imageKeptLocal: "Image captured in this page only. Agree to local processing before asking about it.",
    modelChecking: "Checking local vision model…",
    modelReady: "Local vision model ready: {model}.",
    modelMissing: "Local vision model is not installed: {model}.",
    modelUnavailable: "Local vision model is unavailable. Start Ollama and install {model}.",
    serverUnavailable: "The Project SEE server is unavailable. Start app.py before asking about images.",
    analysisInProgress: "Analyzing this image with the local vision model…",
    analysisQueued: "Image analysis is waiting for the local model…",
    analysisRunning: "The local model is analyzing the image…",
    analysisComplete: "Answer based on the captured image.",
    analysisFailed: "Image analysis failed.",
    consentRequired: "Agree to local image processing before asking a question.",
    captureFirst: "Capture an image before asking a question.",
    ocrReady: "Available languages: {languages}",
    ocrUnavailable: "Tesseract OCR or its language data is unavailable. See setup instructions.",
    ocrProcessing: "Reading text with Tesseract…",
    ocrComplete: "Text recognition complete. The extracted text is shown below.",
    noTextFound: "No readable text was recognized.",
    speechUnavailable: "Speech output is unavailable in this browser. Answers remain visible.",
    speechInstructions: "Speech uses voices installed in this browser or operating system. Keep surrounding sounds audible.",
    voicesChecking: "Checking browser speech voices…",
    voiceAvailable: "A speech voice for {language} is available.",
    voiceFallback: "No {language} voice is available. Speech will use an English or system voice when possible.",
    voiceNoVoices: "No browser voices are listed yet. The system default voice may be used.",
    noSpeechToRepeat: "There is no spoken message to repeat yet.",
    english: "English",
    telugu: "Telugu",
    hindi: "Hindi",
    systemSpeechFallback: "Speech output is unavailable in this browser."
  },
  te: {
    skipLink: "ప్రధాన విషయానికి వెళ్లండి",
    dashboardNav: "డాష్‌బోర్డ్",
    visionNav: "విజన్",
    voiceNav: "వాయిస్ అవుట్‌పుట్",
    historyNav: "చరిత్ర",
    safetyNav: "భద్రత సమాచారం",
    settings: "సెట్టింగ్‌లు",
    openSettings: "వ్యక్తిగత సెట్టింగ్‌లన్నింటినీ తెరవండి",
    interfaceLanguage: "ఇంటర్‌ఫేస్ మరియు AI సమాధాన భాష",
    speechLanguage: "ప్రాధాన్య వాయిస్ భాష",
    ocrLanguage: "టెక్స్ట్ గుర్తింపు భాష (Tesseract)",
    fontSize: "అక్షరాల పరిమాణం",
    highContrast: "అధిక కాంట్రాస్ట్ మోడ్",
    spokenConfirmations: "చర్యల చిన్న ధృవీకరణలను వినిపించండి",
    keyboardShortcuts: "కీబోర్డ్ షార్ట్‌కట్‌లు",
    shortcutStart: "సహాయకుడు/కెమెరాను ప్రారంభించండి లేదా పాజ్ చేయండి",
    shortcutRead: "తీసిన చిత్రంలోని వచనాన్ని చదవండి",
    shortcutRepeat: "చివరి మాటలను మళ్లీ వినండి",
    shortcutHint: "టెక్స్ట్ ఫీల్డ్‌లో టైప్ చేస్తున్నప్పుడు షార్ట్‌కట్‌లు పనిచేయవు.",
    quickControl: "త్వరిత నియంత్రణ",
    startAssistant: "సహాయకుడిని ప్రారంభించండి",
    pauseAssistant: "సహాయకుడిని పాజ్ చేయండి",
    launchHelp: "స్థిర చిత్రం కోసం కెమెరాను ప్రారంభిస్తుంది. పాజ్ చేస్తే కెమెరా ఆగుతుంది.",
    assistantStarted: "సహాయకుడు ప్రారంభమయ్యాడు. కొనసాగించడానికి చిత్రాన్ని తీయండి.",
    assistantPaused: "సహాయకుడు పాజ్ అయ్యాడు. కెమెరా యాక్సెస్ ఆగింది.",
    imageCaptureConfirmation: "చిత్రం తీసారు.",
    cameraStarted: "కెమెరా ప్రారంభమైంది.",
    cameraStopped: "కెమెరా ఆగింది.",
    cameraAlreadyOn: "కెమెరా ఇప్పటికే ఆన్‌లో ఉంది.",
    shortcutNeedImage: "వచనాన్ని చదవడానికి ముందు చిత్రాన్ని తీయండి.",
    contextCleared: "చిత్రం మరియు సంభాషణ తొలగించబడ్డాయి.",
    speechStopped: "మాట్లాడటం ఆగింది.",
    fontDefault: "సాధారణం (18 px)",
    fontLarge: "పెద్దది (20 px)",
    fontLarger: "ఇంకా పెద్దది (24 px)",
    fontLargest: "అత్యంత పెద్దది (28 px)",
    settingsNote: "ఎంపికలు ఈ పరికరంలోని స్థానిక SQLite డేటాబేస్‌లో సేవ్ చేయబడతాయి. మానవ సమీక్షించిన అనువాదాలు అందుబాటులోకి వచ్చే వరకు భద్రత, సమ్మతి, సేవా వైఫల్యం మరియు కదలిక పరిమితుల సందేశాలు ఆంగ్లంలోనే ఉంటాయి. AI సమాధానాల అనువాదాలు తప్పుగా ఉండవచ్చు. టెక్స్ట్ గుర్తింపు కోసం ఎంచుకున్న Tesseract భాషా డేటా ఉపయోగించబడుతుంది.",
    speechAndOcrNote: "AI సమాధానాలు మీరు ఎంచుకున్న మాటల భాషలో వినిపిస్తాయి. OCR వచనం అనువదించబడదు; సరిపడే వాయిస్ ఉంటే ఎంచుకున్న OCR భాషలో చదవబడుతుంది.",
    cameraControls: "కెమెరా నియంత్రణలు",
    snapshotAlt: "ప్రస్తుత సంభాషణ కోసం తీసిన చిత్రం",
    conversationLabel: "ప్రస్తుత చిత్రంపై సంభాషణ",
    cameraInput: "కెమెరా ఇన్‌పుట్",
    camera: "కెమెరా",
    startCamera: "కెమెరా ప్రారంభించండి",
    stopCamera: "కెమెరా ఆపండి",
    cameraOn: "కెమెరా ఆన్‌లో ఉంది",
    cameraReady: "కెమెరా సిద్ధంగా ఉంది",
    cameraNeedsCheck: "ప్రాప్యతను పరీక్షించడానికి కెమెరాను ప్రారంభించండి",
    available: "అందుబాటులో ఉంది",
    unavailable: "Unavailable",
    ready: "సిద్ధంగా ఉంది: {model}",
    notInstalled: "ఇన్‌స్టాల్ కాలేదు: {model}",
    serverAvailable: "అందుబాటులో ఉంది",
    serverStatusUnavailable: "Unavailable",
    databaseStatus: "స్థానిక డేటాబేస్",
    databaseConnected: "కనెక్ట్ అయింది",
    databaseUnavailable: "అందుబాటులో లేదు",
    localAssistant: "స్థానిక విజన్ సహాయకుడు",
    assistantTitle: "తీసిన చిత్రం గురించి అడగండి",
    assistantIntro: "ఒక స్థిర చిత్రాన్ని తీసి, ప్రశ్న అడగండి, కనిపించే వస్తువులను గుర్తించండి, దృశ్యాన్ని వివరించండి లేదా వచనాన్ని చదవమని కోరండి. అభ్యర్థన పంపి, క్రింద సమ్మతి ఇచ్చే వరకు విశ్లేషణకు ఏదీ పంపబడదు. ఈ పరికరంలోని స్థానిక సేవలే విశ్లేషణ చేస్తాయి; ఈ యాప్ చిత్రాన్ని సేవ్ చేయదు.",
    capture: "ప్రస్తుత చిత్రాన్ని తీయండి",
    clearContext: "చిత్రం మరియు సంభాషణను తొలగించండి",
    readText: "చిత్రంలోని వచనాన్ని చదవండి",
    snapshotLabel: "ఈ సంభాషణలో ఉపయోగించే చిత్రం",
    questionLabel: "ఈ చిత్రం గురించి మీ ప్రశ్న",
    questionPlaceholder: "ఉదాహరణకు: నా ముందు ఏముంది?",
    ask: "చిత్రం గురించి అడగండి",
    repeatAnswer: "చివరి సమాధానాన్ని మళ్లీ వినండి",
    stopSpeaking: "మాట్లాడటాన్ని ఆపండి",
    serviceStatus: "సేవ స్థితి",
    serviceTitle: "ఈ నమూనా ఏమి చేయగలదు",
    cameraPreview: "వెబ్ కెమెరా ప్రివ్యూ",
    projectServer: "Project SEE సర్వర్",
    visionModel: "స్థానిక విజన్ మోడల్",
    ocrEngine: "Tesseract వచన గుర్తింపు",
    questions: "వస్తువులు/దృశ్యాల ప్రశ్నలు",
    imageAnswers: "చిత్రం ఆధారిత సమాధానాలు",
    audio: "ఆడియో",
    speechTitle: "మాట్లాడే సందేశాలు",
    repeatMessage: "చివరి సందేశాన్ని మళ్లీ వినండి",
    objectServiceName: "స్థానిక వస్తువుల గుర్తింపు",
    objectReady: "సిద్ధంగా ఉంది ({model}; చిత్రంలోని స్థానాలు మాత్రమే)",
    objectUnavailable: "అందుబాటులో లేదు — స్థానిక విజన్ మోడల్ సిద్ధంగా లేదు",
    identifyObjects: "కనిపించే వస్తువులను గుర్తించండి",
    describeScene: "ఈ దృశ్యాన్ని వివరించండి",
    voiceCommandsHeading: "వాయిస్ ఆదేశాలు (నొక్కి మాట్లాడండి)",
    voiceCommandButton: "ఒక ఆదేశం వినండి",
    stopListening: "వినడం ఆపండి",
    voiceCommandUnsupported: "ఈ బ్రౌజర్‌లో వాయిస్ ఆదేశాలు అందుబాటులో లేవు.",
    voiceCommandConsentRequired: "వినడానికి ముందు మైక్రోఫోన్ సమ్మతి ఇవ్వండి.",
    voiceCommandListening: "ఒక ఆదేశం కోసం వింటోంది…",
    voiceCommandStopped: "వాయిస్ ఆదేశాల వినికిడి ఆగింది.",
    voiceCommandNoSpeech: "మాట గుర్తించబడలేదు. మళ్లీ ప్రయత్నించండి.",
    voiceCommandDenied: "మైక్రోఫోన్ అనుమతి నిరాకరించబడింది. బ్రౌజర్ సెట్టింగ్‌లలో అనుమతించి మళ్లీ ప్రయత్నించండి.",
    voiceCommandNoMicrophone: "మైక్రోఫోన్ కనబడలేదు. మైక్రోఫోన్‌ను కనెక్ట్ చేసి మళ్లీ ప్రయత్నించండి.",
    voiceCommandError: "ఈ వాయిస్ ఆదేశాన్ని బ్రౌజర్ గుర్తించలేకపోయింది.",
    voiceCommandNotUnderstood: "ఆ ఆదేశం అర్థం కాలేదు. ఉదాహరణ ఆదేశాల్లో ఒకటి చెప్పండి.",
    voiceCommandHeard: "విన్నది: {command}",
    voiceCommandNeedCamera: "దృశ్యం గురించి అడగడానికి ముందు కెమెరాను ప్రారంభించండి.",
    voiceCommandNeedImageConsent: "విశ్లేషణకు ముందు చిత్ర ప్రాసెసింగ్ సమ్మతి పెట్టెను ఎంచుకోండి.",
    cameraOff: "కెమెరా ఆఫ్‌లో ఉంది",
    cameraPreviewOff: "కెమెరా ప్రివ్యూ ఆఫ్‌లో ఉంది.",
    cameraStartPrompt: "సిద్ధంగా ఉన్నప్పుడు కెమెరాను ప్రారంభించండి. బ్రౌజర్ అనుమతి అడగవచ్చు.",
    cameraActive: "కెమెరా ప్రివ్యూ ఈ పరికరంలో ఉంది. ప్రశ్న అడగడానికి లేదా వచనం చదవడానికి ముందు స్థిర చిత్రాన్ని తీయండి.",
    imageCaptured: "చిత్రం తీసారు. మీరు సమ్మతి ఇచ్చి ప్రశ్న లేదా వచన గుర్తింపు అభ్యర్థన పంపే వరకు అది ఈ పేజీలోనే ఉంటుంది.",
    captureFailed: "ఈ బ్రౌజర్‌లో చిత్రాన్ని తీయలేకపోయాము.",
    modelChecking: "స్థానిక విజన్ మోడల్‌ను తనిఖీ చేస్తోంది…",
    modelReady: "స్థానిక విజన్ మోడల్ సిద్ధంగా ఉంది: {model}.",
    modelMissing: "స్థానిక విజన్ మోడల్ ఇన్‌స్టాల్ కాలేదు: {model}.",
    analysisInProgress: "స్థానిక విజన్ మోడల్‌తో చిత్రాన్ని విశ్లేషిస్తోంది…",
    analysisQueued: "చిత్ర విశ్లేషణ స్థానిక మోడల్ కోసం వేచి ఉంది…",
    analysisRunning: "స్థానిక మోడల్ చిత్రం విశ్లేషిస్తోంది…",
    analysisComplete: "తీసిన చిత్రంపై ఆధారపడిన సమాధానం.",
    ocrReady: "అందుబాటులో ఉన్న భాషలు: {languages}",
    ocrProcessing: "Tesseract‌తో వచనాన్ని చదువుతోంది…",
    ocrComplete: "వచన గుర్తింపు పూర్తయింది. గుర్తించిన వచనం క్రింద ఉంది.",
    noTextFound: "చదవగలిగే వచనం గుర్తించబడలేదు.",
    speechUnavailable: "ఈ బ్రౌజర్‌లో మాటల అవుట్‌పుట్ లేదు. సమాధానాలు తెరపై కనిపిస్తాయి.",
    voicesChecking: "బ్రౌజర్ వాయిస్‌లను తనిఖీ చేస్తోంది…",
    voiceAvailable: "{language} వాయిస్ అందుబాటులో ఉంది.",
    voiceFallback: "{language} వాయిస్ లేదు. సాధ్యమైతే ఆంగ్లం లేదా సిస్టమ్ వాయిస్ ఉపయోగించబడుతుంది.",
    voiceNoVoices: "బ్రౌజర్ వాయిస్‌లు ఇంకా జాబితాలో లేవు. సిస్టమ్ డిఫాల్ట్ వాయిస్ ఉపయోగించవచ్చు.",
    noSpeechToRepeat: "మళ్లీ వినడానికి మాట్లాడిన సందేశం లేదు.",
    english: "ఆంగ్లం",
    telugu: "తెలుగు",
    hindi: "హిందీ",
    systemSpeechFallback: "ఈ బ్రౌజర్‌లో మాటల అవుట్‌పుట్ లేదు."
  },
  hi: {
    skipLink: "मुख्य सामग्री पर जाएँ",
    dashboardNav: "डैशबोर्ड",
    visionNav: "विज़न",
    voiceNav: "वाणी आउटपुट",
    historyNav: "इतिहास",
    safetyNav: "सुरक्षा जानकारी",
    settings: "सेटिंग्स",
    openSettings: "सभी व्यक्तिगत सेटिंग्स खोलें",
    interfaceLanguage: "इंटरफ़ेस और AI उत्तर की भाषा",
    speechLanguage: "पसंदीदा बोलने की भाषा",
    ocrLanguage: "टेक्स्ट पहचान की भाषा (Tesseract)",
    fontSize: "अक्षर का आकार",
    highContrast: "हाई-कॉन्ट्रास्ट मोड",
    spokenConfirmations: "कार्रवाई की छोटी पुष्टि बोलें",
    keyboardShortcuts: "कीबोर्ड शॉर्टकट",
    shortcutStart: "सहायक/कैमरा शुरू या रोकें",
    shortcutRead: "कैप्चर की गई छवि का टेक्स्ट पढ़ें",
    shortcutRepeat: "पिछली आवाज़ दोहराएँ",
    shortcutHint: "टेक्स्ट फ़ील्ड में लिखते समय शॉर्टकट काम नहीं करते।",
    quickControl: "त्वरित नियंत्रण",
    startAssistant: "सहायक शुरू करें",
    pauseAssistant: "सहायक रोकें",
    launchHelp: "स्थिर छवि के लिए कैमरा शुरू करता है। रोकने पर कैमरा बंद होगा।",
    assistantStarted: "सहायक शुरू हो गया। जारी रखने के लिए छवि कैप्चर करें।",
    assistantPaused: "सहायक रुक गया। कैमरा एक्सेस बंद हो गया है।",
    imageCaptureConfirmation: "छवि कैप्चर हो गई।",
    cameraStarted: "कैमरा शुरू हो गया।",
    cameraStopped: "कैमरा बंद हो गया।",
    cameraAlreadyOn: "कैमरा पहले से चालू है।",
    shortcutNeedImage: "टेक्स्ट पढ़ने से पहले छवि कैप्चर करें।",
    contextCleared: "छवि और बातचीत मिटा दी गई।",
    speechStopped: "बोलना रोक दिया गया।",
    fontDefault: "डिफ़ॉल्ट (18 px)",
    fontLarge: "बड़ा (20 px)",
    fontLarger: "और बड़ा (24 px)",
    fontLargest: "सबसे बड़ा (28 px)",
    settingsNote: "पसंद इस डिवाइस के स्थानीय SQLite डेटाबेस में सहेजी जाती हैं। मानव-समीक्षित अनुवाद उपलब्ध होने तक सुरक्षा, सहमति, सेवा-विफलता और चलने-फिरने की सीमाओं वाले संदेश अंग्रेज़ी में रहेंगे। AI उत्तरों के अनुवाद गलत हो सकते हैं। टेक्स्ट पहचान के लिए चुना गया Tesseract भाषा डेटा उपयोग होगा।",
    speechAndOcrNote: "AI उत्तर पसंदीदा बोलने की भाषा में सुनाए जाते हैं। OCR टेक्स्ट का अनुवाद नहीं होता; उपयुक्त आवाज़ होने पर उसे चुनी गई OCR भाषा में पढ़ा जाता है।",
    cameraControls: "कैमरा नियंत्रण",
    snapshotAlt: "वर्तमान बातचीत के लिए कैप्चर की गई छवि",
    conversationLabel: "वर्तमान छवि के बारे में बातचीत",
    cameraInput: "कैमरा इनपुट",
    camera: "कैमरा",
    startCamera: "कैमरा शुरू करें",
    stopCamera: "कैमरा बंद करें",
    cameraOn: "कैमरा चालू है",
    cameraReady: "कैमरा तैयार है",
    cameraNeedsCheck: "एक्सेस जाँचने के लिए कैमरा शुरू करें",
    available: "उपलब्ध",
    unavailable: "Unavailable",
    ready: "तैयार: {model}",
    notInstalled: "इंस्टॉल नहीं है: {model}",
    serverAvailable: "उपलब्ध",
    serverStatusUnavailable: "Unavailable",
    databaseStatus: "स्थानीय डेटाबेस",
    databaseConnected: "कनेक्ट है",
    databaseUnavailable: "उपलब्ध नहीं",
    localAssistant: "स्थानीय विज़न सहायक",
    assistantTitle: "कैप्चर की गई छवि के बारे में पूछें",
    assistantIntro: "एक स्थिर छवि कैप्चर करें, फिर प्रश्न पूछें, दिखाई देने वाली वस्तुओं की पहचान करें, दृश्य का वर्णन करें या टेक्स्ट पढ़ने का अनुरोध करें। अनुरोध भेजकर सहमति देने तक विश्लेषण के लिए कुछ नहीं भेजा जाएगा। विश्लेषण इसी डिवाइस की स्थानीय सेवाएँ करती हैं; यह ऐप छवि सहेजता नहीं है।",
    capture: "वर्तमान छवि कैप्चर करें",
    clearContext: "छवि और बातचीत मिटाएँ",
    readText: "छवि का टेक्स्ट पढ़ें",
    snapshotLabel: "इस बातचीत में उपयोग की गई छवि",
    questionLabel: "इस छवि के बारे में आपका प्रश्न",
    questionPlaceholder: "उदाहरण: मेरे सामने क्या है?",
    ask: "छवि के बारे में पूछें",
    repeatAnswer: "पिछला उत्तर फिर सुनें",
    stopSpeaking: "बोलना रोकें",
    serviceStatus: "सेवा की स्थिति",
    serviceTitle: "यह प्रोटोटाइप क्या कर सकता है",
    cameraPreview: "वेब कैमरा पूर्वावलोकन",
    projectServer: "Project SEE सर्वर",
    visionModel: "स्थानीय विज़न मॉडल",
    ocrEngine: "Tesseract टेक्स्ट पहचान",
    questions: "वस्तु/दृश्य संबंधी प्रश्न",
    imageAnswers: "छवि-आधारित उत्तर",
    audio: "ऑडियो",
    speechTitle: "बोले गए संदेश",
    repeatMessage: "पिछला संदेश फिर सुनें",
    objectServiceName: "स्थानीय वस्तु पहचान",
    objectReady: "तैयार ({model}; केवल छवि में स्थिति)",
    objectUnavailable: "उपलब्ध नहीं — स्थानीय विज़न मॉडल तैयार नहीं है",
    identifyObjects: "दिखाई देने वाली वस्तुएँ पहचानें",
    describeScene: "इस दृश्य का वर्णन करें",
    voiceCommandsHeading: "वॉइस कमांड (दबाकर बोलें)",
    voiceCommandButton: "एक कमांड सुनें",
    stopListening: "सुनना बंद करें",
    voiceCommandUnsupported: "इस ब्राउज़र में वॉइस कमांड समर्थित नहीं हैं।",
    voiceCommandConsentRequired: "सुनने से पहले माइक्रोफ़ोन की सहमति दें।",
    voiceCommandListening: "एक कमांड सुना जा रहा है…",
    voiceCommandStopped: "वॉइस कमांड सुनना बंद हुआ।",
    voiceCommandNoSpeech: "कोई आवाज़ पहचानी नहीं गई। फिर कोशिश करें।",
    voiceCommandDenied: "माइक्रोफ़ोन अनुमति अस्वीकार हुई। ब्राउज़र सेटिंग्स में अनुमति देकर फिर कोशिश करें।",
    voiceCommandNoMicrophone: "माइक्रोफ़ोन नहीं मिला। माइक्रोफ़ोन जोड़कर फिर कोशिश करें।",
    voiceCommandError: "ब्राउज़र इस वॉइस कमांड को पहचान नहीं सका।",
    voiceCommandNotUnderstood: "कमांड समझ नहीं आया। उदाहरणों में से कोई कमांड बोलें।",
    voiceCommandHeard: "सुना: {command}",
    voiceCommandNeedCamera: "दृश्य के बारे में पूछने से पहले कैमरा शुरू करें।",
    voiceCommandNeedImageConsent: "विश्लेषण से पहले छवि-प्रसंस्करण सहमति बॉक्स चुनें।",
    cameraOff: "कैमरा बंद है",
    cameraPreviewOff: "कैमरा पूर्वावलोकन बंद है।",
    cameraStartPrompt: "तैयार होने पर कैमरा शुरू करें। ब्राउज़र अनुमति माँग सकता है।",
    cameraActive: "कैमरा पूर्वावलोकन इसी डिवाइस पर है। प्रश्न पूछने या टेक्स्ट पढ़ने से पहले स्थिर छवि कैप्चर करें।",
    imageCaptured: "छवि कैप्चर हो गई। सहमति देकर प्रश्न या टेक्स्ट-पहचान अनुरोध भेजने तक यह इसी पेज पर रहेगी।",
    captureFailed: "इस ब्राउज़र में छवि कैप्चर नहीं हो सकी।",
    modelChecking: "स्थानीय विज़न मॉडल जाँचा जा रहा है…",
    modelReady: "स्थानीय विज़न मॉडल तैयार है: {model}।",
    modelMissing: "स्थानीय विज़न मॉडल इंस्टॉल नहीं है: {model}।",
    analysisInProgress: "स्थानीय विज़न मॉडल से छवि का विश्लेषण हो रहा है…",
    analysisQueued: "छवि विश्लेषण स्थानीय मॉडल की प्रतीक्षा कर रहा है…",
    analysisRunning: "स्थानीय मॉडल छवि का विश्लेषण कर रहा है…",
    analysisComplete: "कैप्चर की गई छवि पर आधारित उत्तर।",
    ocrReady: "उपलब्ध भाषाएँ: {languages}",
    ocrProcessing: "Tesseract से टेक्स्ट पढ़ा जा रहा है…",
    ocrComplete: "टेक्स्ट पहचान पूरी हुई। पहचाना गया टेक्स्ट नीचे है।",
    noTextFound: "पढ़ने योग्य टेक्स्ट नहीं मिला।",
    speechUnavailable: "इस ब्राउज़र में वाक् आउटपुट उपलब्ध नहीं है। उत्तर स्क्रीन पर दिखेंगे।",
    voicesChecking: "ब्राउज़र की आवाज़ें जाँची जा रही हैं…",
    voiceAvailable: "{language} की आवाज़ उपलब्ध है।",
    voiceFallback: "{language} की आवाज़ उपलब्ध नहीं है। संभव होने पर अंग्रेज़ी या सिस्टम आवाज़ उपयोग होगी।",
    voiceNoVoices: "ब्राउज़र की आवाज़ें अभी सूचीबद्ध नहीं हैं। सिस्टम की डिफ़ॉल्ट आवाज़ उपयोग हो सकती है।",
    noSpeechToRepeat: "दोहराने के लिए अभी कोई बोला गया संदेश नहीं है।",
    english: "अंग्रेज़ी",
    telugu: "तेलुगु",
    hindi: "हिन्दी",
    systemSpeechFallback: "इस ब्राउज़र में वाक् आउटपुट उपलब्ध नहीं है।"
  }
};

const languageTags = { en: "en-US", te: "te-IN", hi: "hi-IN" };
const preview = document.getElementById("camera-preview");
const emptyPreview = document.getElementById("camera-empty");
const startButton = document.getElementById("start-camera");
const stopButton = document.getElementById("stop-camera");
const cameraStatus = document.getElementById("camera-status");
const cameraMessage = document.getElementById("camera-message");
const cameraService = document.getElementById("camera-service");
const serverStatus = document.getElementById("server-status");
const databaseStatus = document.getElementById("database-status");
const visionService = document.getElementById("vision-service");
const ocrService = document.getElementById("ocr-service");
const objectService = document.getElementById("object-service");
const repeatButton = document.getElementById("repeat-message");
const speechStatus = document.getElementById("speech-status");
const speechMessage = document.getElementById("speech-message");
const voiceAvailability = document.getElementById("voice-availability");
const settingsStatus = document.getElementById("settings-status");
const captureButton = document.getElementById("capture-image");
const retakeButton = document.getElementById("retake-image");
const clearContextButton = document.getElementById("clear-context");
const readTextButton = document.getElementById("read-text");
const identifyObjectsButton = document.getElementById("identify-objects");
const describeSceneButton = document.getElementById("describe-scene");
const snapshotContainer = document.getElementById("snapshot-container");
const snapshotPreview = document.getElementById("snapshot-preview");
const assistantStatus = document.getElementById("assistant-status");
const analysisProgress = document.getElementById("analysis-progress");
const ocrStatus = document.getElementById("ocr-status");
const conversation = document.getElementById("conversation");
const questionForm = document.getElementById("question-form");
const questionInput = document.getElementById("question-input");
const imageConsent = document.getElementById("image-consent");
const askButton = document.getElementById("ask-question");
const repeatAnswerButton = document.getElementById("repeat-answer");
const stopSpeechButton = document.getElementById("stop-speech");
const interfaceLanguageSelect = document.getElementById("interface-language");
const speechLanguageSelect = document.getElementById("speech-language");
const ocrLanguageSelect = document.getElementById("ocr-language");
const fontSizeSelect = document.getElementById("font-size");
const highContrastCheckbox = document.getElementById("high-contrast");
const spokenConfirmationsCheckbox = document.getElementById("spoken-confirmations");
const startAssistantButton = document.getElementById("start-assistant");
const assistantControlStatus = document.getElementById("assistant-control-status");
const voiceCommandConsent = document.getElementById("voice-command-consent");
const voiceCommandButton = document.getElementById("voice-command-button");
const voiceCommandStatus = document.getElementById("voice-command-status");

const defaultPreferences = {
  interface_language: "en",
  speech_language: "en",
  ocr_language: "en",
  font_size: 18,
  high_contrast: false,
  spoken_confirmations: true,
  speech_voice_uri: "",
  speech_rate: 1.0,
  automatic_speech_output: true,
  object_detection_confidence: 0.5,
  ai_analysis_interval_seconds: 0,
  capture_max_dimension: 1280,
  camera_processing_enabled: true,
  save_analysis_history: false,
};
let cameraStream = null;
let cameraStartPending = false;
let cameraStartRequestId = 0;
let assistantActive = false;
let lastSpokenMessage = "";
let lastSpokenLanguage = "en";
let lastSpeechTimestamp = 0;
let lastAssistantSpeech = "";
let lastAssistantSpeechLanguage = "en";
let snapshotDataUrl = null;
let conversationHistory = [];
let visionModelReady = false;
let isProcessing = false;
let installedOcrLanguages = [];
let serviceHealth = null;
let voiceRecognition = null;
let voiceCommandListening = false;
let userPreferences = { ...defaultPreferences };
let preferencesLoaded = false;
let preferencesSaveQueue = Promise.resolve();

function getTranslation(key) {
  const language = interfaceLanguageSelect.value;
  return translations[language][key] || translations.en[key] || key;
}

function getLanguageTranslation(key, language) {
  const languageTranslations = translations[language] || translations.en;
  return languageTranslations[key] || translations.en[key] || key;
}

function applyInterfaceLanguage() {
  const language = interfaceLanguageSelect.value;
  document.documentElement.lang = languageTags[language];
  conversation.lang = languageTags[language];
  document.querySelectorAll("[data-i18n]").forEach((element) => {
    element.textContent = getTranslation(element.dataset.i18n);
  });
  document.querySelectorAll("[data-i18n-placeholder]").forEach((element) => {
    element.setAttribute("placeholder", getTranslation(element.dataset.i18nPlaceholder));
  });
  document.querySelectorAll("[data-i18n-aria-label]").forEach((element) => {
    element.setAttribute("aria-label", getTranslation(element.dataset.i18nAriaLabel));
  });
  document.querySelectorAll("[data-i18n-alt]").forEach((element) => {
    element.setAttribute("alt", getTranslation(element.dataset.i18nAlt));
  });
  speechStatus.textContent = "speechSynthesis" in window
    ? getTranslation("speechInstructions")
    : getTranslation("speechUnavailable");
  updateVoiceAvailability();
  renderServiceStatus();
  updateVoiceCommandControls();
  applyAccessibilityPreferences();
}

function applyAccessibilityPreferences() {
  document.documentElement.style.setProperty("--base-font-size", `${fontSizeSelect.value}px`);
  document.documentElement.dataset.highContrast = highContrastCheckbox.checked
    ? "true"
    : "false";
  updateAssistantButton();
}

function updateAssistantButton() {
  const active = assistantActive && Boolean(cameraStream);
  startAssistantButton.textContent = getTranslation(active ? "pauseAssistant" : "startAssistant");
  startAssistantButton.setAttribute("aria-pressed", String(active));
  startAssistantButton.disabled =
    !preferencesLoaded || !userPreferences.camera_processing_enabled || cameraStartPending;
}

function updateCameraPermission() {
  const allowed = preferencesLoaded && userPreferences.camera_processing_enabled;
  if (!allowed && cameraStream) {
    stopCamera();
    cameraMessage.textContent = "Camera and image processing were disabled in personal settings.";
    cameraMessage.lang = "en";
  }
  if (!cameraStream) {
    startButton.disabled = !allowed || cameraStartPending;
    stopButton.disabled = true;
    captureButton.disabled = true;
    cameraService.textContent = allowed
      ? getTranslation("cameraNeedsCheck")
      : preferencesLoaded
        ? "Camera and image processing are disabled in personal settings."
        : "Settings are unavailable; camera access is disabled.";
    cameraService.lang = allowed
      ? languageTags[interfaceLanguageSelect.value]
      : "en";
  }
  updateAssistantButton();
}

function setCameraStatus(state) {
  const labels = {
    off: "cameraOff",
    starting: "cameraStarting",
    active: "cameraActiveStatus",
    error: "cameraError",
  };
  cameraStatus.textContent = getTranslation(labels[state]);
  cameraStatus.classList.remove(
    "status-off",
    "status-starting",
    "status-active",
    "status-error",
  );
  cameraStatus.classList.add(`status-${state}`);
  cameraStatus.lang = languageTags[interfaceLanguageSelect.value];
}

function cameraErrorMessage(error) {
  switch (error && error.name) {
    case "NotAllowedError":
    case "PermissionDeniedError":
      return getTranslation("cameraPermissionDenied");
    case "NotFoundError":
    case "DevicesNotFoundError":
      return getTranslation("cameraNotFound");
    case "NotReadableError":
    case "TrackStartError":
      return getTranslation("cameraInUse");
    case "OverconstrainedError":
    case "ConstraintNotSatisfiedError":
      return getTranslation("cameraConstraint");
    case "AbortError":
      return getTranslation("cameraInterrupted");
    default:
      return getTranslation("cameraFailed");
  }
}

function announceAction(key) {
  const message = getTranslation(key);
  assistantControlStatus.textContent = message;
  assistantControlStatus.lang = languageTags[interfaceLanguageSelect.value];
  if (spokenConfirmationsCheckbox.checked) {
    speak(message, interfaceLanguageSelect.value);
  }
}

function applyStoredPreferences(saved) {
  userPreferences = { ...defaultPreferences, ...saved };
  if (Object.prototype.hasOwnProperty.call(translations, userPreferences.interface_language)) {
    interfaceLanguageSelect.value = userPreferences.interface_language;
  }
  if (Object.prototype.hasOwnProperty.call(translations, userPreferences.speech_language)) {
    speechLanguageSelect.value = userPreferences.speech_language;
  }
  if (Object.prototype.hasOwnProperty.call(translations, userPreferences.ocr_language)) {
    ocrLanguageSelect.value = userPreferences.ocr_language;
  }
  fontSizeSelect.value = String(userPreferences.font_size);
  highContrastCheckbox.checked = userPreferences.high_contrast;
  spokenConfirmationsCheckbox.checked = userPreferences.spoken_confirmations;
}

async function loadPreferences() {
  try {
    const response = await fetch("/api/settings", { cache: "no-store" });
    const saved = await response.json();
    if (!response.ok) {
      throw new Error(saved.error || "Settings could not be loaded from the local database.");
    }
    applyStoredPreferences(saved);
    preferencesLoaded = true;
    applyInterfaceLanguage();
    updateCameraPermission();
    updateAskButton();
  } catch (error) {
    preferencesLoaded = false;
    settingsStatus.textContent =
      "Settings could not be loaded from the local database. Camera access is disabled until available.";
    settingsStatus.lang = "en";
    cameraMessage.textContent = settingsStatus.textContent;
    cameraMessage.lang = "en";
    updateCameraPermission();
    updateAskButton();
    updateVoiceCommandControls();
  }
}

function preferencesPayload() {
  return {
    interface_language: interfaceLanguageSelect.value,
    speech_language: speechLanguageSelect.value,
    ocr_language: ocrLanguageSelect.value,
    font_size: Number(fontSizeSelect.value),
    high_contrast: highContrastCheckbox.checked,
    spoken_confirmations: spokenConfirmationsCheckbox.checked,
    speech_voice_uri: userPreferences.speech_voice_uri,
    speech_rate: userPreferences.speech_rate,
    automatic_speech_output: userPreferences.automatic_speech_output,
    object_detection_confidence: userPreferences.object_detection_confidence,
    ai_analysis_interval_seconds: userPreferences.ai_analysis_interval_seconds,
    capture_max_dimension: userPreferences.capture_max_dimension,
    camera_processing_enabled: userPreferences.camera_processing_enabled,
    save_analysis_history: userPreferences.save_analysis_history,
  };
}

function savePreferences() {
  if (!preferencesLoaded) {
    settingsStatus.textContent =
      "Settings are not loaded; changes cannot be saved until the local database is available.";
    settingsStatus.lang = "en";
    return Promise.resolve();
  }
  const payload = preferencesPayload();
  preferencesSaveQueue = preferencesSaveQueue.then(async () => {
    try {
      const response = await fetch("/api/settings", {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      const saved = await response.json();
      if (!response.ok) {
        throw new Error(saved.error || "Settings could not be saved to the local database.");
      }
      userPreferences = saved;
      updateCameraPermission();
      updateAskButton();
      settingsStatus.textContent = "";
    } catch (error) {
      settingsStatus.textContent = error.message ||
        "Settings could not be saved to the local database.";
      settingsStatus.lang = "en";
    }
  });
  return preferencesSaveQueue;
}

function updateAskButton() {
  askButton.disabled =
    !preferencesLoaded ||
    !userPreferences.camera_processing_enabled ||
    !snapshotDataUrl ||
    !imageConsent.checked ||
    !visionModelReady ||
    isProcessing;
  readTextButton.disabled =
    !preferencesLoaded ||
    !userPreferences.camera_processing_enabled ||
    !snapshotDataUrl ||
    !imageConsent.checked ||
    isProcessing;
  identifyObjectsButton.disabled =
    !preferencesLoaded ||
    !userPreferences.camera_processing_enabled ||
    !snapshotDataUrl ||
    !imageConsent.checked ||
    !visionModelReady ||
    isProcessing;
  describeSceneButton.disabled = identifyObjectsButton.disabled;
}

function addConversationMessage(role, text, language = interfaceLanguageSelect.value) {
  const message = document.createElement("p");
  message.className = `conversation-message ${role}`;
  message.lang = languageTags[language] || "en";
  message.textContent = text;
  conversation.appendChild(message);
  conversation.scrollTop = conversation.scrollHeight;
}

function languageName(code) {
  const keys = { en: "english", te: "telugu", hi: "hindi" };
  return getTranslation(keys[code] || "english");
}

function voiceForLanguage(code) {
  if (!("speechSynthesis" in window)) {
    return { voice: null, language: code, fallback: true };
  }

  const voices = window.speechSynthesis.getVoices();
  const matches = voices.filter((voice) =>
    voice.lang.toLowerCase().split("-")[0] === code
  );
  if (matches.length) {
    const savedVoice = code === userPreferences.speech_language
      ? matches.find((voice) => voice.voiceURI === userPreferences.speech_voice_uri)
      : null;
    return {
      voice: savedVoice || matches.find((voice) => voice.default) || matches[0],
      language: code,
      fallback: false,
    };
  }

  const englishVoice = voices.find((voice) =>
    voice.lang.toLowerCase().startsWith("en")
  );
  return {
    voice: englishVoice || null,
    language: englishVoice ? "en" : code,
    fallback: true,
  };
}

function updateVoiceAvailability() {
  if (!("speechSynthesis" in window)) {
    voiceAvailability.textContent = getTranslation("speechUnavailable");
    speechStatus.textContent = getTranslation("speechUnavailable");
    return;
  }

  const voices = window.speechSynthesis.getVoices();
  if (!voices.length) {
    voiceAvailability.textContent = getTranslation("voiceNoVoices");
    return;
  }

  const code = speechLanguageSelect.value;
  const hasVoice = voices.some((voice) =>
    voice.lang.toLowerCase().split("-")[0] === code
  );
  voiceAvailability.textContent = hasVoice
    ? getTranslation("voiceAvailable").replace("{language}", languageName(code))
    : getTranslation("voiceFallback").replace("{language}", languageName(code));
}

function renderServiceStatus() {
  if (!serviceHealth) {
    return;
  }

  const online = serviceHealth.status === "ok";
  serverStatus.textContent = online
    ? getTranslation("serverAvailable")
    : getTranslation("serverStatusUnavailable");
  serverStatus.lang = online ? languageTags[interfaceLanguageSelect.value] : "en";

  const database = serviceHealth.database || {};
  const databaseOnline = database.status === "connected";
  databaseStatus.textContent = getTranslation(
    databaseOnline ? "databaseConnected" : "databaseUnavailable",
  );
  databaseStatus.lang = languageTags[interfaceLanguageSelect.value];

  const vision = serviceHealth.vision || {};
  visionModelReady = vision.status === "ready";
  visionService.textContent = visionModelReady
    ? getTranslation("ready").replace("{model}", vision.model)
    : vision.status === "model-not-installed"
      ? getTranslation("notInstalled").replace("{model}", vision.model)
      : getTranslation("unavailable");
  visionService.lang = visionModelReady || vision.status === "model-not-installed"
    ? languageTags[interfaceLanguageSelect.value]
    : "en";

  const ocr = serviceHealth.ocr || {};
  installedOcrLanguages = (ocr.supported_languages || []).map((item) => item.code);
  ocrService.textContent = installedOcrLanguages.length
    ? getTranslation("ocrReady").replace(
      "{languages}",
      installedOcrLanguages.map(languageName).join(", "),
    )
    : getTranslation("ocrUnavailable");
  ocrService.lang = installedOcrLanguages.length
    ? languageTags[interfaceLanguageSelect.value]
    : "en";
  const objectDetection = serviceHealth.object_detection || {};
  objectService.textContent = objectDetection.status === "ready"
    ? getTranslation("objectReady").replace("{model}", vision.model || "Ollama VLM")
    : getTranslation("objectUnavailable");
  objectService.lang = languageTags[interfaceLanguageSelect.value];
  if (!installedOcrLanguages.length && ocr.message) {
    ocrStatus.textContent = ocr.message;
    ocrStatus.lang = "en";
  }

  if (!snapshotDataUrl && conversation.childElementCount === 0 && !isProcessing) {
    assistantStatus.textContent = visionModelReady
      ? getTranslation("modelReady").replace("{model}", vision.model)
      : vision.message ||
        (vision.status === "model-not-installed"
          ? getTranslation("modelMissing").replace("{model}", vision.model)
          : getTranslation("modelUnavailable").replace("{model}", vision.model || "qwen2.5vl:3b"));
    assistantStatus.lang = visionModelReady ? languageTags[interfaceLanguageSelect.value] : "en";
  }
}

function speak(message, preferredLanguage = speechLanguageSelect.value, options = {}) {
  const now = Date.now();
  if (!options.force && message === lastSpokenMessage && now - lastSpeechTimestamp < 6000) {
    return;
  }
  lastSpokenMessage = message;
  lastSpokenLanguage = preferredLanguage;
  speechMessage.lang = languageTags[preferredLanguage] || "en";
  speechMessage.textContent = message;
  repeatButton.disabled = false;
  if (!options.explicit && !userPreferences.automatic_speech_output) {
    return;
  }
  if (!("speechSynthesis" in window)) {
    speechMessage.textContent = getTranslation("systemSpeechFallback");
    speechMessage.lang = languageTags[interfaceLanguageSelect.value];
    return;
  }

  lastSpeechTimestamp = now;
  window.speechSynthesis.cancel();
  const selected = voiceForLanguage(preferredLanguage);
  const utterance = new SpeechSynthesisUtterance(message);
  utterance.rate = userPreferences.speech_rate;
  utterance.lang = selected.voice
    ? selected.voice.lang
    : selected.fallback
      ? ""
      : languageTags[preferredLanguage];
  if (selected.voice) {
    utterance.voice = selected.voice;
  }
  speechMessage.lang = languageTags[preferredLanguage] || "en";
  if (selected.fallback && preferredLanguage !== "en") {
    voiceAvailability.textContent = getTranslation("voiceFallback")
      .replace("{language}", languageName(preferredLanguage));
  }
  speechMessage.textContent = message;
  window.speechSynthesis.speak(utterance);
}

function clearImageContext() {
  if ("speechSynthesis" in window) {
    window.speechSynthesis.cancel();
  }
  snapshotDataUrl = null;
  conversationHistory = [];
  lastSpokenMessage = "";
  lastAssistantSpeech = "";
  snapshotPreview.removeAttribute("src");
  snapshotContainer.hidden = true;
  conversation.replaceChildren();
  imageConsent.checked = false;
  questionInput.value = "";
  clearContextButton.disabled = true;
  retakeButton.disabled = true;
  repeatButton.disabled = true;
  repeatAnswerButton.disabled = true;
  assistantStatus.textContent = "";
  ocrStatus.textContent = "";
  assistantControlStatus.textContent = getTranslation("contextCleared");
  assistantControlStatus.lang = languageTags[interfaceLanguageSelect.value];
  updateAskButton();
  announceAction("contextCleared");
}

function stopCamera() {
  cameraStartRequestId += 1;
  if (cameraStream) {
    cameraStream.getTracks().forEach((track) => track.stop());
    cameraStream = null;
  }
  preview.srcObject = null;
  preview.classList.remove("is-active");
  emptyPreview.hidden = false;
  startButton.disabled =
    !preferencesLoaded || !userPreferences.camera_processing_enabled;
  stopButton.disabled = true;
  captureButton.disabled = true;
  retakeButton.disabled = !snapshotDataUrl;
  setCameraStatus("off");
  cameraMessage.textContent = getTranslation("cameraStartPrompt");
  cameraMessage.lang = languageTags[interfaceLanguageSelect.value];
  cameraService.textContent = getTranslation("cameraNeedsCheck");
  cameraStatus.lang = cameraService.lang = languageTags[interfaceLanguageSelect.value];
  assistantActive = false;
  updateAssistantButton();
}

async function startCamera() {
  cameraMessage.textContent = "";

  if (!preferencesLoaded) {
    cameraMessage.textContent =
      "Settings are not available. Camera access is disabled until settings load.";
    cameraMessage.lang = "en";
    return false;
  }
  if (!userPreferences.camera_processing_enabled) {
    cameraMessage.textContent =
      "Camera and image processing are disabled in personal settings.";
    cameraMessage.lang = "en";
    return false;
  }
  if (cameraStream) {
    return true;
  }
  if (cameraStartPending) {
    return false;
  }

  if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
    cameraMessage.textContent = window.isSecureContext
      ? getTranslation("cameraUnavailable")
      : getTranslation("cameraSecureContext");
    cameraMessage.lang = cameraStatus.lang = cameraService.lang = "en";
    setCameraStatus("error");
    cameraService.textContent = getTranslation("unavailable");
    speak(cameraMessage.textContent, "en");
    return false;
  }
  if (!window.isSecureContext) {
    const message = getTranslation("cameraSecureContext");
    setCameraStatus("error");
    cameraService.textContent = getTranslation("unavailable");
    cameraMessage.textContent = message;
    cameraMessage.lang = "en";
    speak(message, "en");
    return false;
  }

  const requestId = ++cameraStartRequestId;
  cameraStartPending = true;
  startButton.disabled = true;
  setCameraStatus("starting");
  cameraService.textContent = getTranslation("cameraStarting");
  cameraMessage.textContent = getTranslation("cameraStarting");
  try {
    let stream;
    try {
      stream = await navigator.mediaDevices.getUserMedia({
        audio: false,
        video: { facingMode: { ideal: "environment" } },
      });
    } catch (error) {
      if (!["OverconstrainedError", "ConstraintNotSatisfiedError"].includes(error && error.name)) {
        throw error;
      }
      stream = await navigator.mediaDevices.getUserMedia({
        audio: false,
        video: true,
      });
    }
    if (
      requestId !== cameraStartRequestId ||
      !preferencesLoaded ||
      !userPreferences.camera_processing_enabled
    ) {
      stream.getTracks().forEach((track) => track.stop());
      cameraMessage.textContent =
        "Camera and image processing were disabled in personal settings.";
      cameraMessage.lang = "en";
      startButton.disabled = true;
      return false;
    }
    cameraStream = stream;
    preview.srcObject = cameraStream;
    await preview.play();
    if (requestId !== cameraStartRequestId) {
      stream.getTracks().forEach((track) => track.stop());
      return false;
    }
    stream.getVideoTracks().forEach((track) => {
      track.addEventListener("ended", () => {
        if (cameraStream !== stream) {
          return;
        }
        cameraStream = null;
        preview.srcObject = null;
        preview.classList.remove("is-active");
        emptyPreview.hidden = false;
        startButton.disabled =
          !preferencesLoaded || !userPreferences.camera_processing_enabled;
        stopButton.disabled = true;
        captureButton.disabled = true;
        assistantActive = false;
        setCameraStatus("error");
        cameraService.textContent = getTranslation("unavailable");
        cameraMessage.textContent = getTranslation("cameraEnded");
        cameraMessage.lang = "en";
        updateAssistantButton();
      }, { once: true });
    });
    preview.classList.add("is-active");
    emptyPreview.hidden = true;
    startButton.disabled = true;
    stopButton.disabled = false;
    captureButton.disabled = false;
    setCameraStatus("active");
    cameraMessage.lang = languageTags[interfaceLanguageSelect.value];
    cameraService.textContent = getTranslation("cameraReady");
    cameraService.lang = languageTags[interfaceLanguageSelect.value];
    cameraMessage.textContent = getTranslation("cameraActive");
    assistantActive = true;
    updateAssistantButton();
    return true;
  } catch (error) {
    if (cameraStream) {
      cameraStream.getTracks().forEach((track) => track.stop());
    }
    cameraStream = null;
    preview.srcObject = null;
    startButton.disabled =
      !preferencesLoaded || !userPreferences.camera_processing_enabled;
    const message = cameraErrorMessage(error);
    setCameraStatus("error");
    cameraService.textContent = getTranslation("unavailable");
    cameraMessage.textContent = message;
    cameraStatus.lang = cameraService.lang = cameraMessage.lang = "en";
    speak(message, "en");
    assistantActive = false;
    updateAssistantButton();
    return false;
  } finally {
    cameraStartPending = false;
    updateAssistantButton();
  }
}

async function toggleAssistant() {
  if (cameraStartPending) {
    return;
  }
  if (assistantActive && cameraStream) {
    if ("speechSynthesis" in window) {
      window.speechSynthesis.cancel();
    }
    stopCamera();
    announceAction("assistantPaused");
    return;
  }

  const started = await startCamera();
  if (!started) {
    assistantControlStatus.textContent = getTranslation("cameraUnavailable");
    assistantControlStatus.lang = "en";
    return;
  }

  if (visionModelReady) {
    announceAction("assistantStarted");
  } else {
    const model = serviceHealth && serviceHealth.vision && serviceHealth.vision.model
      ? serviceHealth.vision.model
      : "qwen2.5vl:3b";
    const warning = getTranslation("modelUnavailable").replace("{model}", model);
    assistantControlStatus.textContent = warning;
    assistantControlStatus.lang = "en";
    if (spokenConfirmationsCheckbox.checked) {
      speak(warning, "en");
    }
  }
}

function captureImage() {
  if (
    !cameraStream ||
    cameraStream.getVideoTracks().every((track) => track.readyState !== "live") ||
    !preview.videoWidth ||
    !preview.videoHeight
  ) {
    cameraMessage.textContent = getTranslation("captureNotReady");
    return;
  }

  const maxDimension = userPreferences.capture_max_dimension || 1280;
  const scale = Math.min(1, maxDimension / Math.max(preview.videoWidth, preview.videoHeight));
  const canvas = document.createElement("canvas");
  canvas.width = Math.round(preview.videoWidth * scale);
  canvas.height = Math.round(preview.videoHeight * scale);
  const context = canvas.getContext("2d");
  if (!context) {
    assistantStatus.textContent = getTranslation("captureFailed");
    return;
  }

  try {
    context.drawImage(preview, 0, 0, canvas.width, canvas.height);
    snapshotDataUrl = canvas.toDataURL("image/jpeg", 0.82);
  } catch (error) {
    assistantStatus.textContent = getTranslation("captureFailed");
    assistantStatus.lang = "en";
    return;
  }
  snapshotPreview.src = snapshotDataUrl;
  snapshotContainer.hidden = false;
  clearContextButton.disabled = false;
  retakeButton.disabled = false;
  conversationHistory = [];
  conversation.replaceChildren();
  if ("speechSynthesis" in window) {
    window.speechSynthesis.cancel();
  }
  lastSpokenMessage = "";
  lastAssistantSpeech = "";
  repeatAnswerButton.disabled = true;
  repeatButton.disabled = true;
  imageConsent.checked = false;
  assistantStatus.textContent = getTranslation("imageKeptLocal");
  cameraMessage.textContent = getTranslation("imageCaptured");
  assistantStatus.lang = cameraMessage.lang = "en";
  updateAskButton();
  announceAction("imageCaptureConfirmation");
}

async function checkServer() {
  try {
    const response = await fetch("/api/health", { cache: "no-store" });
    if (!response.ok) {
      throw new Error(`Health check returned ${response.status}`);
    }
    serviceHealth = await response.json();
    renderServiceStatus();
  } catch (error) {
    serviceHealth = { status: "unavailable" };
    renderServiceStatus();
    assistantStatus.textContent = getTranslation("serverUnavailable");
    assistantStatus.lang = "en";
  }
  updateAskButton();
}

async function askAboutImage(event) {
  event.preventDefault();
  await submitImageAnalysis(questionInput.value.trim(), "vision");
}

async function submitImageAnalysis(question, analysisType) {
  if (isProcessing) {
    return;
  }
  if (!snapshotDataUrl) {
    assistantStatus.textContent = getTranslation("captureFirst");
    return;
  }
  if (!imageConsent.checked) {
    assistantStatus.textContent = getTranslation("consentRequired");
    imageConsent.focus();
    return;
  }
  if (!question) {
    questionInput.focus();
    return;
  }

  isProcessing = true;
  updateAskButton();
  analysisProgress.hidden = false;
  assistantStatus.textContent = getTranslation("analysisInProgress");
  try {
    const result = await submitAndWaitForAnalysis({
        image: snapshotDataUrl,
        question,
        history: conversationHistory,
        consent: imageConsent.checked,
        response_language: interfaceLanguageSelect.value,
        speech_language: speechLanguageSelect.value,
        analysis_type: analysisType,
      });

    const displayedQuestion = analysisType === "object_detection"
      ? getTranslation("identifyObjects")
      : analysisType === "scene_description"
        ? getTranslation("describeScene")
        : question;
    addConversationMessage("user", displayedQuestion);
    addConversationMessage("assistant", result.answer);
    conversationHistory.push(
      { role: "user", content: question },
      { role: "assistant", content: result.answer },
    );
    conversationHistory = conversationHistory.slice(-8);
    lastAssistantSpeech = result.speech_text || result.answer;
    lastAssistantSpeechLanguage = speechLanguageSelect.value;
    assistantStatus.textContent = result.history_warning || getTranslation("analysisComplete");
    assistantStatus.lang = result.history_warning
      ? "en"
      : languageTags[interfaceLanguageSelect.value];
    speak(lastAssistantSpeech, lastAssistantSpeechLanguage, { force: true });
    repeatAnswerButton.disabled = false;
    questionInput.value = "";
  } catch (error) {
    addConversationMessage("assistant", error.message, "en");
    assistantStatus.textContent = getTranslation("analysisFailed");
    assistantStatus.lang = "en";
    speak(error.message, "en");
  } finally {
    isProcessing = false;
    analysisProgress.hidden = true;
    updateAskButton();
  }
}

function startPresetAnalysis(analysisType) {
  const question = analysisType === "object_detection"
    ? getTranslation("identifyObjects")
    : getTranslation("describeScene");
  questionInput.value = question;
  return submitImageAnalysis(question, analysisType);
}

async function requestJson(url, options = {}, timeoutMs = 10000) {
  const controller = new AbortController();
  const timeout = window.setTimeout(() => controller.abort(), timeoutMs);
  try {
    const response = await fetch(url, {
      ...options,
      signal: controller.signal,
    });
    const result = await response.json();
    if (!response.ok) {
      throw new Error(result.error || `The local service returned ${response.status}.`);
    }
    return result;
  } catch (error) {
    if (error.name === "AbortError") {
      throw new Error("The local service did not respond in time. Please try again.");
    }
    throw error;
  } finally {
    window.clearTimeout(timeout);
  }
}

async function submitAndWaitForAnalysis(payload) {
  const task = await requestJson(
    "/api/assistant/tasks",
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    },
  );
  const deadline = Date.now() + 125000;
  let pollDelay = 0;
  while (Date.now() < deadline) {
    assistantStatus.textContent = getTranslation(
      task.status === "running" ? "analysisRunning" : "analysisQueued",
    );
    if (pollDelay) {
      await new Promise((resolve) => window.setTimeout(resolve, pollDelay));
    }
    const status = await requestJson(
      `/api/assistant/tasks/${encodeURIComponent(task.task_id)}`,
      { cache: "no-store" },
    );
    if (status.status === "completed") {
      return status.result;
    }
    if (status.status === "failed") {
      throw new Error(status.error || "The local vision model could not answer.");
    }
    task.status = status.status;
    pollDelay = status.status === "running" ? 1000 : 500;
  }
  throw new Error("Image analysis timed out. Please try again.");
}

async function readTextFromImage() {
  if (isProcessing) {
    return;
  }
  if (!snapshotDataUrl) {
    assistantStatus.textContent = getTranslation("captureFirst");
    return;
  }
  if (!imageConsent.checked) {
    assistantStatus.textContent = getTranslation("consentRequired");
    imageConsent.focus();
    return;
  }

  isProcessing = true;
  updateAskButton();
  analysisProgress.hidden = false;
  ocrStatus.textContent = getTranslation("ocrProcessing");
  try {
    const response = await fetch("/api/assistant/ocr", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        image: snapshotDataUrl,
        language: ocrLanguageSelect.value,
        consent: imageConsent.checked,
      }),
    });
    const result = await response.json();
    if (!response.ok) {
      throw new Error(result.error || "Tesseract could not read text from this image.");
    }

    const recognizedText = result.text ||
      getLanguageTranslation("noTextFound", result.language);
    addConversationMessage("user", getTranslation("readText"));
    addConversationMessage("assistant", recognizedText, result.language);
    conversationHistory.push(
      { role: "user", content: `Read visible text in ${result.language}.` },
      { role: "assistant", content: recognizedText },
    );
    conversationHistory = conversationHistory.slice(-8);
    lastAssistantSpeech = recognizedText;
    lastAssistantSpeechLanguage = result.language;
    ocrStatus.textContent = result.history_warning || getTranslation("ocrComplete");
    ocrStatus.lang = result.history_warning
      ? "en"
      : languageTags[interfaceLanguageSelect.value];
    speak(recognizedText, result.language, { force: true });
    repeatAnswerButton.disabled = false;
  } catch (error) {
    ocrStatus.textContent = error.message;
    ocrStatus.lang = "en";
    speak(error.message, "en");
  } finally {
    isProcessing = false;
    analysisProgress.hidden = true;
    updateAskButton();
  }
}

function speechRecognitionConstructor() {
  return window.SpeechRecognition || window.webkitSpeechRecognition || null;
}

function updateVoiceCommandControls() {
  const supported = Boolean(speechRecognitionConstructor());
  voiceCommandButton.disabled =
    !supported || !voiceCommandConsent.checked || !preferencesLoaded;
  voiceCommandButton.setAttribute("aria-pressed", String(voiceCommandListening));
  voiceCommandButton.textContent = getTranslation(
    voiceCommandListening ? "stopListening" : "voiceCommandButton",
  );
  if (!supported) {
    voiceCommandStatus.textContent = getTranslation("voiceCommandUnsupported");
  } else if (!voiceCommandConsent.checked && !voiceCommandListening) {
    voiceCommandStatus.textContent = getTranslation("voiceCommandConsentRequired");
  }
  voiceCommandStatus.lang = languageTags[interfaceLanguageSelect.value];
}

function stopVoiceRecognition() {
  if (voiceRecognition && voiceCommandListening) {
    voiceCommandListening = false;
    voiceRecognition.abort();
  }
  updateVoiceCommandControls();
}

function startVoiceRecognition() {
  const Recognition = speechRecognitionConstructor();
  if (!Recognition) {
    voiceCommandStatus.textContent = getTranslation("voiceCommandUnsupported");
    return;
  }
  if (!voiceCommandConsent.checked) {
    voiceCommandStatus.textContent = getTranslation("voiceCommandConsentRequired");
    voiceCommandConsent.focus();
    return;
  }
  if (!preferencesLoaded) {
    voiceCommandStatus.textContent =
      "Settings are unavailable. Voice commands cannot be started.";
    voiceCommandStatus.lang = "en";
    return;
  }
  if (voiceCommandListening) {
    voiceCommandListening = false;
    voiceRecognition.stop();
    voiceCommandStatus.textContent = getTranslation("voiceCommandStopped");
    updateVoiceCommandControls();
    return;
  }

  if (!voiceRecognition) {
    voiceRecognition = new Recognition();
    voiceRecognition.continuous = false;
    voiceRecognition.interimResults = false;
    voiceRecognition.maxAlternatives = 1;
    voiceRecognition.onstart = () => {
      voiceCommandListening = true;
      voiceCommandStatus.textContent = getTranslation("voiceCommandListening");
      voiceCommandStatus.lang = languageTags[interfaceLanguageSelect.value];
      updateVoiceCommandControls();
    };
    voiceRecognition.onresult = (event) => {
      const transcript = event.results &&
        event.results[0] &&
        event.results[0][0] &&
        event.results[0][0].transcript;
      voiceCommandListening = false;
      if (typeof transcript !== "string" || !transcript.trim()) {
        voiceCommandStatus.textContent = getTranslation("voiceCommandNoSpeech");
        updateVoiceCommandControls();
        return;
      }
      voiceCommandStatus.textContent = getTranslation("voiceCommandHeard")
        .replace("{command}", transcript.trim());
      voiceCommandStatus.lang = languageTags[interfaceLanguageSelect.value];
      updateVoiceCommandControls();
      void processVoiceCommand(transcript);
    };
    voiceRecognition.onerror = (event) => {
      voiceCommandListening = false;
      const errors = {
        "not-allowed": "voiceCommandDenied",
        "service-not-allowed": "voiceCommandDenied",
        "audio-capture": "voiceCommandNoMicrophone",
        "no-speech": "voiceCommandNoSpeech",
      };
      voiceCommandStatus.textContent = getTranslation(
        errors[event.error] || "voiceCommandError",
      );
      voiceCommandStatus.lang = languageTags[interfaceLanguageSelect.value];
      updateVoiceCommandControls();
    };
    voiceRecognition.onend = () => {
      if (voiceCommandListening) {
        voiceCommandListening = false;
        voiceCommandStatus.textContent = getTranslation("voiceCommandStopped");
        updateVoiceCommandControls();
      }
    };
  }

  voiceRecognition.lang = languageTags[speechLanguageSelect.value] || "en-US";
  try {
    voiceCommandListening = true;
    voiceCommandStatus.textContent = getTranslation("voiceCommandListening");
    voiceCommandStatus.lang = languageTags[interfaceLanguageSelect.value];
    updateVoiceCommandControls();
    voiceRecognition.start();
  } catch (error) {
    voiceCommandListening = false;
    voiceCommandStatus.textContent = getTranslation("voiceCommandError");
    voiceCommandStatus.lang = languageTags[interfaceLanguageSelect.value];
    updateVoiceCommandControls();
  }
}

function classifyVoiceCommand(transcript) {
  const normalized = transcript
    .toLocaleLowerCase()
    .replace(/[.,!?؟।]/g, " ")
    .replace(/\s+/g, " ")
    .trim();
  const commands = {
    start: [
      "start camera", "turn on camera", "open camera",
      "కెమెరా ప్రారంభించండి", "కెమెరా ఆన్ చేయండి",
      "कैमरा शुरू करें", "कैमरा चालू करें",
    ],
    stop: [
      "stop camera", "turn off camera", "close camera",
      "కెమెరా ఆపండి", "కెమెరా ఆఫ్ చేయండి",
      "कैमरा बंद करें", "कैमरा रोकें",
    ],
    objects: [
      "what objects are in front of me", "what is in front of me",
      "identify visible objects", "identify objects",
      "నా ముందు ఏ వస్తువులు ఉన్నాయి", "నా ముందు ఏముంది",
      "मेरे सामने कौन सी वस्तुएँ हैं", "मेरे सामने क्या है",
    ],
    scene: [
      "describe my surroundings", "describe surroundings",
      "describe this room", "what is around me",
      "నా పరిసరాలను వివరించండి", "నా చుట్టూ ఏముంది",
      "मेरे आसपास का वर्णन करें", "मेरे आसपास क्या है",
    ],
    read: [
      "read this text", "read the text", "read text",
      "ఈ వచనాన్ని చదవండి", "వచనాన్ని చదవండి",
      "यह पाठ पढ़ें", "टेक्स्ट पढ़ें",
    ],
  };
  return Object.entries(commands).find(([, phrases]) =>
    phrases.some((phrase) => normalized.includes(phrase)),
  )?.[0] || null;
}

function waitForCameraFrame() {
  if (preview.videoWidth && preview.videoHeight && preview.readyState >= 2) {
    return Promise.resolve(true);
  }
  return new Promise((resolve) => {
    let timer;
    const finish = () => {
      window.clearTimeout(timer);
      preview.removeEventListener("loadeddata", finish);
      resolve(Boolean(preview.videoWidth && preview.videoHeight));
    };
    preview.addEventListener("loadeddata", finish, { once: true });
    timer = window.setTimeout(finish, 4000);
    if (preview.videoWidth && preview.videoHeight && preview.readyState >= 2) {
      finish();
    }
  });
}

async function prepareVoiceImageAnalysis() {
  if (!preferencesLoaded || !userPreferences.camera_processing_enabled) {
    const message = "Camera and image processing are disabled in personal settings.";
    voiceCommandStatus.textContent = message;
    voiceCommandStatus.lang = "en";
    speak(message, "en");
    return false;
  }
  if (!snapshotDataUrl) {
    if (!cameraStream) {
      const message = getTranslation("voiceCommandNeedCamera");
      voiceCommandStatus.textContent = message;
      voiceCommandStatus.lang = languageTags[interfaceLanguageSelect.value];
      speak(message, interfaceLanguageSelect.value);
      return false;
    }
    if (!(await waitForCameraFrame())) {
      voiceCommandStatus.textContent = getTranslation("captureNotReady");
      voiceCommandStatus.lang = languageTags[interfaceLanguageSelect.value];
      return false;
    }
    captureImage();
  }

  if (!snapshotDataUrl) {
    voiceCommandStatus.textContent = getTranslation("captureNotReady");
    voiceCommandStatus.lang = languageTags[interfaceLanguageSelect.value];
    return false;
  }
  if (!imageConsent.checked) {
    const message = getTranslation("voiceCommandNeedImageConsent");
    voiceCommandStatus.textContent = message;
    voiceCommandStatus.lang = languageTags[interfaceLanguageSelect.value];
    imageConsent.focus();
    speak(message, interfaceLanguageSelect.value, { force: true });
    return false;
  }
  return true;
}

async function processVoiceCommand(transcript) {
  const intent = classifyVoiceCommand(transcript);
  if (!intent) {
    const message = getTranslation("voiceCommandNotUnderstood");
    voiceCommandStatus.textContent = message;
    voiceCommandStatus.lang = languageTags[interfaceLanguageSelect.value];
    speak(message, interfaceLanguageSelect.value, { force: true });
    return;
  }

  if (intent === "start") {
    const started = await startCamera();
    if (started) {
      announceAction("cameraStarted");
    } else {
      speak(cameraMessage.textContent || getTranslation("cameraUnavailable"), "en");
    }
    return;
  }
  if (intent === "stop") {
    stopCamera();
    announceAction("cameraStopped");
    return;
  }

  if (!(await prepareVoiceImageAnalysis())) {
    return;
  }
  if (intent === "objects") {
    await startPresetAnalysis("object_detection");
  } else if (intent === "scene") {
    await startPresetAnalysis("scene_description");
  } else {
    await readTextFromImage();
  }
}

function onLanguageChange() {
  applyInterfaceLanguage();
  savePreferences();
  updateVoiceAvailability();
}

function handleKeyboardShortcut(event) {
  if (
    !event.altKey ||
    !event.shiftKey ||
    event.ctrlKey ||
    event.metaKey ||
    event.repeat ||
    !(event.target instanceof Element) ||
    event.target.closest("input, textarea, select, [contenteditable]")
  ) {
    return;
  }

  const key = event.key.toLowerCase();
  if (!["c", "r", "p"].includes(key)) {
    return;
  }

  event.preventDefault();
  if (key === "c") {
    toggleAssistant();
    return;
  }
  if (key === "r") {
    if (!snapshotDataUrl) {
      const message = getTranslation("shortcutNeedImage");
      assistantControlStatus.textContent = message;
      assistantControlStatus.lang = languageTags[interfaceLanguageSelect.value];
      (cameraStream ? captureButton : startAssistantButton).focus();
      speak(message, interfaceLanguageSelect.value, { force: true });
      return;
    }
    if (!imageConsent.checked) {
      const message = translations.en.consentRequired;
      assistantControlStatus.textContent = message;
      assistantControlStatus.lang = "en";
      imageConsent.focus();
      speak(message, "en", { force: true });
      return;
    }
    readTextFromImage();
    return;
  }

  if (lastSpokenMessage) {
    speak(lastSpokenMessage, lastSpokenLanguage, { force: true, explicit: true });
  } else {
    const message = getTranslation("noSpeechToRepeat");
    speechMessage.textContent = message;
    speechMessage.lang = languageTags[interfaceLanguageSelect.value];
    speak(message, interfaceLanguageSelect.value, { force: true, explicit: true });
  }
}

startAssistantButton.addEventListener("click", toggleAssistant);
startButton.addEventListener("click", async () => {
  if (await startCamera()) {
    announceAction("cameraStarted");
  }
});
stopButton.addEventListener("click", () => {
  stopCamera();
  announceAction("cameraStopped");
});
captureButton.addEventListener("click", captureImage);
retakeButton.addEventListener("click", captureImage);
clearContextButton.addEventListener("click", clearImageContext);
readTextButton.addEventListener("click", readTextFromImage);
identifyObjectsButton.addEventListener("click", () => {
  startPresetAnalysis("object_detection");
});
describeSceneButton.addEventListener("click", () => {
  startPresetAnalysis("scene_description");
});
questionForm.addEventListener("submit", askAboutImage);
imageConsent.addEventListener("change", updateAskButton);
voiceCommandButton.addEventListener("click", startVoiceRecognition);
voiceCommandConsent.addEventListener("change", () => {
  if (!voiceCommandConsent.checked) {
    stopVoiceRecognition();
  } else {
    updateVoiceCommandControls();
  }
});
interfaceLanguageSelect.addEventListener("change", onLanguageChange);
speechLanguageSelect.addEventListener("change", () => {
  userPreferences.speech_voice_uri = "";
  savePreferences();
  updateVoiceAvailability();
});
ocrLanguageSelect.addEventListener("change", savePreferences);
fontSizeSelect.addEventListener("change", () => {
  applyAccessibilityPreferences();
  savePreferences();
});
highContrastCheckbox.addEventListener("change", () => {
  applyAccessibilityPreferences();
  savePreferences();
});
spokenConfirmationsCheckbox.addEventListener("change", savePreferences);
repeatButton.addEventListener("click", () => {
  if (lastSpokenMessage) {
    speak(lastSpokenMessage, lastSpokenLanguage, { force: true, explicit: true });
  } else {
    speechMessage.textContent = getTranslation("noSpeechToRepeat");
  }
});
repeatAnswerButton.addEventListener("click", () => {
  if (lastAssistantSpeech) {
    speak(lastAssistantSpeech, lastAssistantSpeechLanguage, { force: true, explicit: true });
  }
});
stopSpeechButton.addEventListener("click", () => {
  if ("speechSynthesis" in window) {
    window.speechSynthesis.cancel();
  }
  speechMessage.textContent = getTranslation("speechStopped");
  speechMessage.lang = languageTags[interfaceLanguageSelect.value];
});

window.addEventListener("keydown", handleKeyboardShortcut);
window.addEventListener("pagehide", () => {
  stopCamera();
  stopVoiceRecognition();
});
document.querySelectorAll(".sidebar-link[href^='#']").forEach((link) => {
  link.addEventListener("click", () => {
    document.querySelectorAll(".sidebar-link").forEach((item) => {
      item.classList.remove("is-active");
      item.removeAttribute("aria-current");
    });
    link.classList.add("is-active");
    link.setAttribute("aria-current", "page");
  });
});
if ("speechSynthesis" in window) {
  speechStatus.textContent = getTranslation("speechInstructions");
  window.speechSynthesis.addEventListener("voiceschanged", updateVoiceAvailability);
} else {
  speechStatus.textContent = getTranslation("speechUnavailable");
}

async function initializePage() {
  setCameraStatus("off");
  cameraMessage.textContent = getTranslation("cameraStartPrompt");
  emptyPreview.textContent = getTranslation("cameraPreviewOff");
  assistantStatus.textContent = getTranslation("modelChecking");
  updateCameraPermission();
  await loadPreferences();
  cameraStatus.textContent = getTranslation("cameraOff");
  emptyPreview.textContent = getTranslation("cameraPreviewOff");
  assistantStatus.textContent = getTranslation("modelChecking");
  if (preferencesLoaded) {
    cameraMessage.textContent = getTranslation("cameraStartPrompt");
  }
  checkServer();
}

initializePage();
window.addEventListener("focus", () => {
  loadPreferences();
});
