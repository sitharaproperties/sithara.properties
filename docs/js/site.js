/* Sithara Properties — shared site script
   Handles: header/footer, EN/HI/TE language switch, project cards & project pages, WhatsApp enquiry forms. */
(function () {
  'use strict';

  var PHONE = '917702400616';
  var PHONE_DISPLAY = '+91 77024 00616';
  var EMAIL = 'sitharaproperties@gmail.com';
  var LANGS = ['en', 'hi', 'te'];

  /* ---------- Translations: key -> [English, Hindi, Telugu] ---------- */
  var K = {
    nav_home: ['Home', 'होम', 'హోమ్'],
    nav_projects: ['Projects', 'प्रोजेक्ट्स', 'ప్రాజెక్టులు'],
    nav_about: ['About Us', 'हमारे बारे में', 'మా గురించి'],
    nav_contact: ['Contact', 'संपर्क', 'సంప్రదించండి'],
    nav_gallery: ['Gallery', 'गैलरी', 'గ్యాలరీ'],
    nav_location: ['Location', 'स्थान', 'ప్రదేశం'],
    cta_explore_our: ['Explore Our Projects', 'हमारे प्रोजेक्ट्स देखें', 'మా ప్రాజెక్టులను చూడండి'],
    view_all: ['View all projects', 'सभी प्रोजेक्ट्स देखें', 'అన్ని ప్రాజెక్టులను చూడండి'],
    gallery_title: ['Gallery', 'गैलरी', 'గ్యాలరీ'],
    gallery_sub: ['A look at our projects. Images are illustrative placeholders for now.', 'हमारे प्रोजेक्ट्स की झलक। अभी चित्र केवल उदाहरण हैं।', 'మా ప్రాజెక్టుల ఒక చూపు. ప్రస్తుతం చిత్రాలు ఉదాహరణ కోసం మాత్రమే.'],
    location_title: ['Locations', 'लोकेशन', 'ప్రదేశాలు'],
    location_sub: ['Where our projects are in Hyderabad', 'हैदराबाद में हमारे प्रोजेक्ट्स कहाँ हैं', 'హైదరాబాద్‌లో మా ప్రాజెక్టులు ఎక్కడ ఉన్నాయి'],
    open_maps: ['Open area in Google Maps', 'Google Maps में क्षेत्र खोलें', 'Google Mapsలో ప్రాంతాన్ని తెరవండి'],
    map_note: ['Exact project addresses and approved location maps will be added on each project page.', 'सटीक प्रोजेक्ट पते और स्वीकृत लोकेशन मैप हर प्रोजेक्ट पेज पर जोड़े जाएँगे।', 'ఖచ్చితమైన ప్రాజెక్ట్ చిరునామాలు, ఆమోదించిన లొకేషన్ మ్యాప్‌లు ప్రతి ప్రాజెక్ట్ పేజీలో జోడించబడతాయి.'],
    amen_title: ['Our Amenities', 'हमारी सुविधाएँ', 'మా సౌకర్యాలు'],
    amen_sub: ['A complete lifestyle, within your community', 'आपकी कम्युनिटी में संपूर्ण जीवनशैली', 'మీ కమ్యూనిటీలోనే సంపూర్ణ జీవనశైలి'],
    amen_note: ['Amenities vary by project. See each project page for confirmed details.', 'सुविधाएँ प्रोजेक्ट के अनुसार अलग होती हैं। पुष्ट जानकारी हर प्रोजेक्ट पेज पर देखें।', 'సౌకర్యాలు ప్రాజెక్ట్‌ను బట్టి మారుతాయి. నిర్ధారిత వివరాల కోసం ప్రతి ప్రాజెక్ట్ పేజీని చూడండి.'],
    am1: ['Clubhouse', 'क्लबहाउस', 'క్లబ్‌హౌస్'],
    am2: ['Swimming Pool', 'स्विमिंग पूल', 'స్విమ్మింగ్ పూల్'],
    am3: ['Green Parks', 'हरे-भरे पार्क', 'పచ్చని పార్కులు'],
    am4: ['Kids\' Play Area', 'बच्चों का खेल क्षेत्र', 'పిల్లల ఆట స్థలం'],
    am5: ['Sports Facilities', 'खेल सुविधाएँ', 'క్రీడా సౌకర్యాలు'],
    am6: ['Wellness Zone', 'वेलनेस ज़ोन', 'వెల్‌నెస్ జోన్'],
    about_lead: ['We believe in creating more than just homes — we create lifestyles. With a commitment to quality, design and trust, we bring you spaces where you can truly belong.', 'हम सिर्फ़ घर नहीं बनाते — हम जीवनशैली गढ़ते हैं। गुणवत्ता, डिज़ाइन और भरोसे के प्रति प्रतिबद्धता के साथ, हम आपको ऐसी जगहें देते हैं जहाँ आप सचमुच अपनापन महसूस करें।', 'మేము కేవలం ఇళ్లను కాదు — జీవనశైలులను సృష్టిస్తాము. నాణ్యత, డిజైన్, నమ్మకం పట్ల నిబద్ధతతో, మీరు నిజంగా మీదిగా భావించే ప్రదేశాలను అందిస్తాము.'],
    cta_visit: ['Book a Site Visit', 'साइट विज़िट बुक करें', 'సైట్ విజిట్ బుక్ చేయండి'],
    cta_enquire: ['Enquire Now', 'अभी पूछताछ करें', 'ఇప్పుడే వివరాలు అడగండి'],
    cta_explore: ['Explore Projects', 'प्रोजेक्ट्स देखें', 'ప్రాజెక్టులను చూడండి'],
    cta_explore_project: ['Explore Project', 'प्रोजेक्ट देखें', 'ప్రాజెక్టును చూడండి'],
    cta_more: ['Know More', 'और जानें', 'మరింత తెలుసుకోండి'],
    cta_call: ['Call', 'कॉल करें', 'కాల్ చేయండి'],
    cta_whatsapp: ['Chat on WhatsApp', 'व्हाट्सऐप पर चैट करें', 'వాట్సాప్‌లో చాట్ చేయండి'],
    tagline: ['Building Better Living', 'बेहतर जीवन का निर्माण', 'మెరుగైన జీవనానికి నిర్మాణం'],

    hero_eyebrow: ['Discover. Explore. Belong.', 'खोजें। जानें। अपनाएँ।', 'కనుగొనండి. అన్వేషించండి. భాగమవ్వండి.'],
    hero_h1: ['Discover spaces that inspire a better life.', 'ऐसी जगहें खोजें जो बेहतर जीवन की प्रेरणा दें।', 'మెరుగైన జీవితానికి స్ఫూర్తినిచ్చే ప్రదేశాలను కనుగొనండి.'],
    hero_sub: ['Premium villas. Serene surroundings. A brighter tomorrow.', 'प्रीमियम विला। शांत वातावरण। एक उज्ज्वल कल।', 'ప్రీమియం విల్లాలు. ప్రశాంత పరిసరాలు. ఉజ్వల భవిష్యత్తు.'],

    proj_title: ['Our Projects', 'हमारे प्रोजेक्ट्स', 'మా ప్రాజెక్టులు'],
    proj_sub: ['Explore the developments we represent in Hyderabad', 'हैदराबाद में हमारे द्वारा प्रस्तुत डेवलपमेंट देखें', 'హైదరాబాద్‌లో మేము ప్రాతినిధ్యం వహిస్తున్న డెవలప్‌మెంట్‌లను చూడండి'],
    type_villas: ['Villas', 'विला', 'విల్లాలు'],
    type_res: ['Residences', 'रेज़िडेंस', 'రెసిడెన్సెస్'],
    status_avail: ['Available', 'उपलब्ध', 'అందుబాటులో ఉంది'],
    status_sold: ['Sold out', 'बिक चुका', 'పూర్తిగా అమ్ముడైంది'],
    badge_sold: ['Sold out', 'बिक चुका', 'అమ్ముడైంది'],
    by: ['by', 'द्वारा', 'ద్వారా'],

    why_title: ['Why Sithara', 'सितारा क्यों', 'ఎందుకు సితార'],
    why_sub: ['Straightforward help for buying or selling a home in Hyderabad.', 'हैदराबाद में घर खरीदने या बेचने के लिए सीधी और स्पष्ट मदद।', 'హైదరాబాద్‌లో ఇల్లు కొనడానికి లేదా అమ్మడానికి సూటిగా, స్పష్టంగా సహాయం.'],
    p1_t: ['Hyderabad focus', 'हैदराबाद पर फ़ोकस', 'హైదరాబాద్‌పై దృష్టి'],
    p1_d: ['We help buyers and sellers across Hyderabad.', 'हम हैदराबाद भर में खरीदारों और विक्रेताओं की मदद करते हैं।', 'హైదరాబాద్ అంతటా కొనుగోలుదారులకు, అమ్మకందారులకు మేము సహాయం చేస్తాము.'],
    p2_t: ['Four projects, one team', 'चार प्रोजेक्ट, एक टीम', 'నాలుగు ప్రాజెక్టులు, ఒకే బృందం'],
    p2_d: ['We hold the mandate to sell four projects, so you can compare options with one team.', 'हमारे पास चार प्रोजेक्ट्स की बिक्री का दायित्व है, इसलिए आप एक ही टीम से विकल्पों की तुलना कर सकते हैं।', 'మేము నాలుగు ప్రాజెక్టులను అమ్మే బాధ్యతను కలిగి ఉన్నాము, కాబట్టి ఒకే బృందంతో ఎంపికలను పోల్చవచ్చు.'],
    p3_t: ['RERA-approved listings', 'RERA-स्वीकृत लिस्टिंग', 'RERA ఆమోదిత లిస్టింగ్‌లు'],
    p3_d: ['All our listings are RERA approved.', 'हमारी सभी लिस्टिंग RERA-स्वीकृत हैं।', 'మా అన్ని లిస్టింగ్‌లు RERA ఆమోదం పొందినవి.'],
    p4_t: ['Talk in your language', 'अपनी भाषा में बात करें', 'మీ భాషలో మాట్లాడండి'],
    p4_d: ['Chat with us on WhatsApp in English, Hindi or Telugu.', 'व्हाट्सऐप पर हमसे अंग्रेज़ी, हिंदी या तेलुगु में बात करें।', 'వాట్సాప్‌లో ఇంగ్లీష్, హిందీ లేదా తెలుగులో మాతో మాట్లాడండి.'],

    life_title: ['A glimpse of the lifestyle', 'जीवनशैली की एक झलक', 'జీవనశైలి ఒక చూపులో'],
    life_sub: ['Images are illustrative. Confirmed amenities are listed on each project page.', 'चित्र केवल उदाहरण के लिए हैं। पुष्ट सुविधाएँ हर प्रोजेक्ट पेज पर दी गई हैं।', 'చిత్రాలు ఉదాహరణ కోసం మాత్రమే. నిర్ధారించిన సౌకర్యాలు ప్రతి ప్రాజెక్ట్ పేజీలో ఉంటాయి.'],
    img_illus: ['Illustrative image', 'उदाहरण चित्र', 'ఉదాహరణ చిత్రం'],

    about_title: ['About Sithara Properties', 'सितारा प्रॉपर्टीज़ के बारे में', 'సితార ప్రాపర్టీస్ గురించి'],
    about_p1: ['Sithara Properties is a Hyderabad-based real estate agency helping people buy and sell apartments, villas, flats and houses. We currently hold the mandate to sell properties in four projects across the city.', 'सितारा प्रॉपर्टीज़ हैदराबाद की एक रियल एस्टेट एजेंसी है, जो अपार्टमेंट, विला, फ़्लैट और घर खरीदने-बेचने में लोगों की मदद करती है। फ़िलहाल शहर के चार प्रोजेक्ट्स में संपत्तियों की बिक्री का दायित्व हमारे पास है।', 'సితార ప్రాపర్టీస్ హైదరాబాద్‌కు చెందిన రియల్ ఎస్టేట్ ఏజెన్సీ. అపార్ట్‌మెంట్లు, విల్లాలు, ఫ్లాట్లు, ఇళ్లను కొనడంలో, అమ్మడంలో ప్రజలకు సహాయం చేస్తుంది. ప్రస్తుతం నగరంలోని నాలుగు ప్రాజెక్టులలో ఆస్తులను అమ్మే బాధ్యత మాకు ఉంది.'],
    about_p2: ['Led by Razak Shaik, we focus on clear information and easy enquiries over WhatsApp.', 'रज़ाक़ शेख के नेतृत्व में, हम स्पष्ट जानकारी और व्हाट्सऐप पर आसान पूछताछ पर ध्यान देते हैं।', 'రజాక్ షేక్ నాయకత్వంలో, స్పష్టమైన సమాచారం మరియు వాట్సాప్‌లో సులభమైన విచారణలపై మేము దృష్టి పెడతాము.'],
    team_title: ['Meet the owner', 'मालिक से मिलें', 'యజమానిని కలవండి'],
    razak_role: ['Owner', 'मालिक', 'యజమాని'],
    razak_bio: ['Razak completed his Master\'s in Dallas and worked with Salesforce. He brings multi-year experience in marketing and in real estate in India.', 'रज़ाक़ ने डलास से मास्टर्स किया और Salesforce में काम किया। उनके पास मार्केटिंग और भारत में रियल एस्टेट का कई वर्षों का अनुभव है।', 'రజాక్ డాలస్‌లో మాస్టర్స్ పూర్తి చేసి, Salesforceలో పనిచేశారు. మార్కెటింగ్ మరియు భారతదేశంలో రియల్ ఎస్టేట్‌లో ఆయనకు అనేక సంవత్సరాల అనుభవం ఉంది.'],

    svc_title: ['Buy & Sell in Hyderabad', 'हैदराबाद में खरीदें और बेचें', 'హైదరాబాద్‌లో కొనండి, అమ్మండి'],
    svc_sub: ['What we help with', 'हम किसमें मदद करते हैं', 'మేము ఏ విషయంలో సహాయం చేస్తాము'],
    svc1: ['Apartments', 'अपार्टमेंट', 'అపార్ట్‌మెంట్లు'],
    svc2: ['Flats', 'फ़्लैट', 'ఫ్లాట్లు'],
    svc3: ['Villas', 'विला', 'విల్లాలు'],
    svc4: ['Houses', 'घर', 'ఇళ్లు'],

    enq_title: ['Ask about a project or book a visit', 'किसी प्रोजेक्ट के बारे में पूछें या विज़िट बुक करें', 'ప్రాజెక్ట్ గురించి అడగండి లేదా విజిట్ బుక్ చేయండి'],
    enq_text: ['Share a few details and we will continue the conversation with you on WhatsApp. After you tap Send in WhatsApp, our team will reply with details and site-visit options.', 'कुछ जानकारी साझा करें, हम व्हाट्सऐप पर आपसे बातचीत जारी रखेंगे। व्हाट्सऐप में Send दबाने के बाद हमारी टीम जानकारी और साइट विज़िट के विकल्पों के साथ जवाब देगी।', 'కొన్ని వివరాలు పంచుకోండి, మేము వాట్సాప్‌లో మీతో సంభాషణ కొనసాగిస్తాము. వాట్సాప్‌లో Send నొక్కిన తర్వాత, మా బృందం వివరాలు మరియు సైట్ విజిట్ ఎంపికలతో సమాధానం ఇస్తుంది.'],
    f_name: ['Name', 'नाम', 'పేరు'],
    f_phone: ['Phone', 'फ़ोन', 'ఫోన్'],
    f_email: ['Email (optional)', 'ईमेल (वैकल्पिक)', 'ఈమెయిల్ (ఐచ్ఛికం)'],
    f_project: ['Interested project', 'रुचि का प्रोजेक्ट', 'ఆసక్తి ఉన్న ప్రాజెక్ట్'],
    f_notsure: ['Not sure yet', 'अभी तय नहीं', 'ఇంకా నిర్ణయించలేదు'],
    f_date: ['Preferred visit date (optional)', 'पसंदीदा विज़िट तिथि (वैकल्पिक)', 'ఇష్టమైన సందర్శన తేదీ (ఐచ్ఛికం)'],
    f_msg: ['Message (optional)', 'संदेश (वैकल्पिक)', 'సందేశం (ఐచ్ఛికం)'],
    f_submit: ['Send on WhatsApp', 'व्हाट्सऐप पर भेजें', 'వాట్సాప్‌లో పంపండి'],
    f_priv: ['Your details are only used to reply to your enquiry. See our Privacy & Terms.', 'आपकी जानकारी का उपयोग केवल आपकी पूछताछ का जवाब देने के लिए होता है। हमारी गोपनीयता और शर्तें देखें।', 'మీ వివరాలు మీ విచారణకు సమాధానం ఇవ్వడానికి మాత్రమే ఉపయోగిస్తాము. మా గోప్యత & నిబంధనలు చూడండి.'],
    err_name: ['Please enter your name.', 'कृपया अपना नाम दर्ज करें।', 'దయచేసి మీ పేరు నమోదు చేయండి.'],
    err_phone: ['Please enter a valid phone number.', 'कृपया सही फ़ोन नंबर दर्ज करें।', 'దయచేసి సరైన ఫోన్ నంబర్ నమోదు చేయండి.'],
    err_email: ['Please enter a valid email address.', 'कृपया सही ईमेल पता दर्ज करें।', 'దయచేసి సరైన ఈమెయిల్ చిరునామా నమోదు చేయండి.'],
    ok_msg: ['Opening WhatsApp… tap Send there to complete your enquiry.', 'व्हाट्सऐप खुल रहा है… अपनी पूछताछ पूरी करने के लिए वहाँ Send दबाएँ।', 'వాట్సాప్ తెరుచుకుంటోంది… మీ విచారణ పూర్తి చేయడానికి అక్కడ Send నొక్కండి.'],

    pp_overview: ['Overview & Key Facts', 'सारांश और मुख्य तथ्य', 'అవలోకనం & ముఖ్య వివరాలు'],
    fl_dev: ['Developer', 'डेवलपर', 'డెవలపర్'],
    fl_loc: ['Location', 'स्थान', 'ప్రదేశం'],
    fl_type: ['Property type', 'संपत्ति का प्रकार', 'ఆస్తి రకం'],
    fl_status: ['Status', 'स्थिति', 'స్థితి'],
    fl_config: ['Configuration', 'कॉन्फ़िगरेशन', 'కాన్ఫిగరేషన్'],
    fl_rera: ['RERA', 'RERA', 'RERA'],
    tbc: ['To be confirmed', 'पुष्टि होनी बाकी', 'నిర్ధారణ కావాలి'],
    rera_val: ['RERA approved', 'RERA-स्वीकृत', 'RERA ఆమోదం పొందింది'],
    pp_gallery: ['Gallery', 'गैलरी', 'గ్యాలరీ'],
    gal_note: ['Images are placeholders for now. Final photos and renders will be labelled as photo or render.', 'अभी चित्र प्लेसहोल्डर हैं। अंतिम फ़ोटो और रेंडर पर फ़ोटो या रेंडर लिखा जाएगा।', 'ప్రస్తుతం చిత్రాలు ప్లేస్‌హోల్డర్లు మాత్రమే. తుది ఫోటోలు, రెండర్‌లపై ఫోటో లేదా రెండర్ అని సూచిస్తాము.'],
    pp_plans: ['Floor Plans & Master Plan', 'फ़्लोर प्लान और मास्टर प्लान', 'ఫ్లోర్ ప్లాన్లు & మాస్టర్ ప్లాన్'],
    plans_ph: ['Floor plans and the master plan will be added here with zoom and download options.', 'फ़्लोर प्लान और मास्टर प्लान यहाँ ज़ूम और डाउनलोड विकल्प के साथ जोड़े जाएँगे।', 'ఫ్లోర్ ప్లాన్లు, మాస్టర్ ప్లాన్ ఇక్కడ జూమ్, డౌన్‌లోడ్ ఎంపికలతో జోడించబడతాయి.'],
    pp_amen: ['Amenities', 'सुविधाएँ', 'సౌకర్యాలు'],
    amen_ph: ['Confirmed amenities will be listed here from the project brochure.', 'पुष्ट सुविधाएँ प्रोजेक्ट ब्रोशर से यहाँ सूचीबद्ध की जाएँगी।', 'నిర్ధారించిన సౌకర్యాలు ప్రాజెక్ట్ బ్రోషర్ నుండి ఇక్కడ జాబితా చేయబడతాయి.'],
    pp_loc: ['Location', 'स्थान', 'ప్రదేశం'],
    loc_ph: ['An approved location map and verified nearby places will be added here.', 'स्वीकृत लोकेशन मैप और सत्यापित आस-पास के स्थान यहाँ जोड़े जाएँगे।', 'ఆమోదించిన లొకేషన్ మ్యాప్, ధృవీకరించిన సమీప ప్రదేశాలు ఇక్కడ జోడించబడతాయి.'],
    pp_price: ['Pricing & Availability', 'कीमत और उपलब्धता', 'ధర & లభ్యత'],
    price_txt: ['Prices and availability change. Contact us for the latest information.', 'कीमतें और उपलब्धता बदलती रहती हैं। ताज़ा जानकारी के लिए हमसे संपर्क करें।', 'ధరలు, లభ్యత మారుతూ ఉంటాయి. తాజా సమాచారం కోసం మమ్మల్ని సంప్రదించండి.'],
    pp_faq: ['Frequently Asked Questions', 'अक्सर पूछे जाने वाले प्रश्न', 'తరచుగా అడిగే ప్రశ్నలు'],
    q1: ['How can I get more details?', 'मैं और जानकारी कैसे पा सकता/सकती हूँ?', 'మరిన్ని వివరాలు ఎలా పొందవచ్చు?'],
    a1: ['Send us an enquiry on WhatsApp. Our team will reply with the latest information.', 'हमें व्हाट्सऐप पर पूछताछ भेजें। हमारी टीम ताज़ा जानकारी के साथ जवाब देगी।', 'వాట్సాప్‌లో మాకు విచారణ పంపండి. మా బృందం తాజా సమాచారంతో సమాధానం ఇస్తుంది.'],
    q2: ['Can I visit the site?', 'क्या मैं साइट देख सकता/सकती हूँ?', 'నేను సైట్‌ను సందర్శించవచ్చా?'],
    a2: ['Yes. Choose Book a Site Visit and tell us your preferred date. We will confirm the schedule with you on WhatsApp.', 'हाँ। साइट विज़िट बुक करें चुनें और अपनी पसंदीदा तिथि बताएँ। हम व्हाट्सऐप पर समय की पुष्टि करेंगे।', 'అవును. సైట్ విజిట్ బుక్ చేయండి ఎంచుకుని మీకు నచ్చిన తేదీ చెప్పండి. వాట్సాప్‌లో షెడ్యూల్‌ను నిర్ధారిస్తాము.'],
    q3: ['What are the prices?', 'कीमतें क्या हैं?', 'ధరలు ఎంత?'],
    a3: ['Prices and availability change, so please contact us for the latest figures.', 'कीमतें और उपलब्धता बदलती रहती हैं, इसलिए ताज़ा जानकारी के लिए हमसे संपर्क करें।', 'ధరలు, లభ్యత మారుతూ ఉంటాయి, కాబట్టి తాజా వివరాల కోసం మమ్మల్ని సంప్రదించండి.'],
    q4: ['Is the project RERA approved?', 'क्या प्रोजेक्ट RERA-स्वीकृत है?', 'ప్రాజెక్ట్ RERA ఆమోదం పొందిందా?'],
    a4: ['Yes. All listings with Sithara Properties are RERA approved.', 'हाँ। सितारा प्रॉपर्टीज़ की सभी लिस्टिंग RERA-स्वीकृत हैं।', 'అవును. సితార ప్రాపర్టీస్‌లోని అన్ని లిస్టింగ్‌లు RERA ఆమోదం పొందినవి.'],
    q5: ['Which languages do you support?', 'आप कौन-सी भाषाओं में सहायता करते हैं?', 'మీరు ఏ భాషల్లో సహాయం చేస్తారు?'],
    a5: ['You can talk to us in English, Hindi or Telugu.', 'आप हमसे अंग्रेज़ी, हिंदी या तेलुगु में बात कर सकते हैं।', 'మీరు మాతో ఇంగ్లీష్, హిందీ లేదా తెలుగులో మాట్లాడవచ్చు.'],
    pp_enq: ['Enquire about this project', 'इस प्रोजेक्ट के बारे में पूछें', 'ఈ ప్రాజెక్ట్ గురించి అడగండి'],
    sold_title: ['This project is sold out', 'यह प्रोजेक्ट बिक चुका है', 'ఈ ప్రాజెక్ట్ పూర్తిగా అమ్ముడైంది'],
    sold_txt: ['All homes in this project have been sold. We would be glad to show you our other projects.', 'इस प्रोजेक्ट के सभी घर बिक चुके हैं। हमें अपने अन्य प्रोजेक्ट्स दिखाकर खुशी होगी।', 'ఈ ప్రాజెక్ట్‌లోని అన్ని ఇళ్లు అమ్ముడయ్యాయి. మా ఇతర ప్రాజెక్టులను చూపించడానికి సంతోషిస్తాము.'],
    other_proj: ['Other projects', 'अन्य प्रोजेक्ट्स', 'ఇతర ప్రాజెక్టులు'],

    contact_title: ['Get in touch', 'हमसे संपर्क करें', 'మమ్మల్ని సంప్రదించండి'],
    contact_sub: ['The fastest way to reach us is WhatsApp.', 'हम तक पहुँचने का सबसे तेज़ तरीक़ा व्हाट्सऐप है।', 'మమ్మల్ని చేరుకోవడానికి వేగవంతమైన మార్గం వాట్సాప్.'],
    c_phone: ['Phone', 'फ़ोन', 'ఫోన్'],
    c_email: ['Email', 'ईमेल', 'ఈమెయిల్'],
    c_wa: ['WhatsApp', 'व्हाट्सऐप', 'వాట్సాప్'],
    c_office: ['Location', 'स्थान', 'ప్రదేశం'],
    office_val: ['Hyderabad, Telangana', 'हैदराबाद, तेलंगाना', 'హైదరాబాద్, తెలంగాణ'],
    c_langs: ['Languages', 'भाषाएँ', 'భాషలు'],
    langs_val: ['English · हिन्दी · తెలుగు', 'English · हिन्दी · తెలుగు', 'English · हिन्दी · తెలుగు'],
    about_page_h: ['About Us', 'हमारे बारे में', 'మా గురించి'],
    about_page_sub: ['Real estate in Hyderabad, made simple.', 'हैदराबाद में रियल एस्टेट, सरल तरीक़े से।', 'హైదరాబాద్‌లో రియల్ ఎస్టేట్, సులభంగా.'],

    f_company: ['Sithara Properties is a Hyderabad-based real estate agency for apartments, villas, flats and houses.', 'सितारा प्रॉपर्टीज़ हैदराबाद की रियल एस्टेट एजेंसी है — अपार्टमेंट, विला, फ़्लैट और घर।', 'సితార ప్రాపర్టీస్ హైదరాబాద్‌కు చెందిన రియల్ ఎస్టేట్ ఏజెన్సీ — అపార్ట్‌మెంట్లు, విల్లాలు, ఫ్లాట్లు, ఇళ్లు.'],
    f_links: ['Quick Links', 'त्वरित लिंक', 'త్వరిత లింకులు'],
    f_projects: ['Projects', 'प्रोजेक्ट्स', 'ప్రాజెక్టులు'],
    f_contact: ['Contact', 'संपर्क', 'సంప్రదించండి'],
    f_rera: ['All listings are RERA approved.', 'सभी लिस्टिंग RERA-स्वीकृत हैं।', 'అన్ని లిస్టింగ్‌లు RERA ఆమోదం పొందినవి.'],
    f_legal: ['Privacy & Terms', 'गोपनीयता और शर्तें', 'గోప్యత & నిబంధనలు'],
    f_copy: ['© 2026 Sithara Properties. All rights reserved.', '© 2026 सितारा प्रॉपर्टीज़। सर्वाधिकार सुरक्षित।', '© 2026 సితార ప్రాపర్టీస్. అన్ని హక్కులు ప్రత్యేకించబడ్డాయి.']
  };

  var lang = 'en';
  try { var saved = localStorage.getItem('sithara_lang'); if (LANGS.indexOf(saved) > -1) lang = saved; } catch (e) {}

  function t(key) { var v = K[key]; return v ? v[LANGS.indexOf(lang)] : key; }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]; }); }
  function wa(text) { return 'https://wa.me/' + PHONE + '?text=' + encodeURIComponent(text); }

  /* ---------- Project data (facts not supplied are shown as "To be confirmed") ---------- */
  var P = [
    { id: 'iconia', file: 'smr-vinay-iconia.html', name: 'SMR Vinay Iconia', dev: null, loc: 'Kondapur, Hyderabad', type: 'type_res', sold: false, img: 'iconia' },
    { id: 'ameya', file: 'ameya-by-tattva.html', name: 'Ameya by Tattva', dev: 'Auro Realty', loc: 'Sansa County, Hyderabad', type: 'type_villas', sold: false, img: 'ameya' },
    { id: 'vessella', file: 'vessella-woods.html', name: 'Vessella Woods', dev: null, loc: 'Kondapur, Hyderabad', type: 'type_res', sold: false, img: 'vesella' },
    { id: 'orange', file: 'orange-county-miyapur.html', name: 'Orange County', dev: null, loc: 'Miyapur, Hyderabad', type: 'type_res', sold: true, img: 'orange' }
  ];

  /* Placeholder image: shows the file name until the real image is dropped into /images */
  function ph(file, cls, alt) {
    return '<div class="ph ' + (cls || 'r43') + '" data-label="' + esc(file) + '"><img src="images/' + esc(file) + '" alt="' + esc(alt || '') + '" loading="lazy" onerror="this.remove()"></div>';
  }

  /* ---------- Header / footer ---------- */
  function renderHeader() {
    var el = document.getElementById('site-header');
    if (!el) return;
    var page = (location.pathname.split('/').pop() || 'index.html');
    function a(href, key) { return '<a href="' + href + '"' + (page === href || (page === '' && href === 'index.html') ? ' class="active"' : '') + '>' + t(key) + '</a>'; }
    var projActive = /^(projects|smr-|ameya-|vessella-|orange-)/.test(page);
    el.innerHTML =
      '<header class="site-header" id="hdr"><div class="wrap">' +
      '<a class="logo" href="index.html" aria-label="Sithara Properties home">' +
      '<img src="images/logo.png" alt="Sithara Properties" onload="this.parentNode.classList.add(\'has-logo\')" onerror="this.remove()">' +
      '<span class="wordmark">SITHARA<small>PROPERTIES</small></span></a>' +
      '<nav class="nav" id="nav" aria-label="Main">' +
      a('index.html', 'nav_home') +
      '<a href="projects.html"' + (projActive ? ' class="active"' : '') + '>' + t('nav_projects') + '</a>' +
      a('about.html', 'nav_about') + a('gallery.html', 'nav_gallery') + a('location.html', 'nav_location') + a('contact.html', 'nav_contact') +
      '<a class="btn sm" href="' + wa('Hi Sithara Properties, I would like to book a site visit.') + '" target="_blank" rel="noopener">' + t('cta_visit') + ' →</a>' +
      '</nav>' +
      '<div class="head-tools"><select class="lang" id="lang" aria-label="Language">' +
      '<option value="en"' + (lang === 'en' ? ' selected' : '') + '>English</option>' +
      '<option value="hi"' + (lang === 'hi' ? ' selected' : '') + '>हिन्दी</option>' +
      '<option value="te"' + (lang === 'te' ? ' selected' : '') + '>తెలుగు</option></select>' +
      '<button class="burger" id="burger" aria-label="Menu" aria-expanded="false">☰</button></div>' +
      '</div></header>';
    document.getElementById('burger').onclick = function () {
      var n = document.getElementById('nav'); var o = n.classList.toggle('open'); this.setAttribute('aria-expanded', o);
    };
    document.getElementById('lang').onchange = function () { setLang(this.value); };
  }

  function renderFooter() {
    var el = document.getElementById('site-footer');
    if (!el) return;
    var links = P.map(function (p) { return '<li><a href="' + p.file + '">' + esc(p.name) + '</a></li>'; }).join('');
    el.innerHTML =
      '<footer class="site-footer"><div class="wrap"><div class="foot-grid">' +
      '<div><div class="wordmark">SITHARA<small>PROPERTIES</small></div><p>' + t('f_company') + '</p><p style="color:var(--gold)">' + t('tagline') + '</p></div>' +
      '<div><h4>' + t('f_links') + '</h4><ul><li><a href="index.html">' + t('nav_home') + '</a></li><li><a href="projects.html">' + t('nav_projects') + '</a></li><li><a href="about.html">' + t('nav_about') + '</a></li><li><a href="gallery.html">' + t('nav_gallery') + '</a></li><li><a href="location.html">' + t('nav_location') + '</a></li><li><a href="contact.html">' + t('nav_contact') + '</a></li><li><a href="privacy-terms.html">' + t('f_legal') + '</a></li></ul></div>' +
      '<div><h4>' + t('f_projects') + '</h4><ul>' + links + '</ul></div>' +
      '<div><h4>' + t('f_contact') + '</h4><ul><li><a href="tel:+' + PHONE + '">' + PHONE_DISPLAY + '</a></li><li><a href="mailto:' + EMAIL + '">' + EMAIL + '</a></li><li><a href="' + wa('Hi Sithara Properties, I have an enquiry.') + '" target="_blank" rel="noopener">' + t('c_wa') + '</a></li><li>' + t('office_val') + '</li></ul></div>' +
      '</div><div class="foot-bottom"><span>' + t('f_copy') + '</span><span>' + t('f_rera') + '</span></div></div></footer>' +
      '<div class="mobile-cta"><a class="btn" href="' + wa('Hi Sithara Properties, I have an enquiry.') + '" target="_blank" rel="noopener">' + t('cta_enquire') + '</a><a class="btn outline" href="tel:+' + PHONE + '">' + t('cta_call') + '</a></div>';
  }

  /* ---------- Project cards ---------- */
  function renderCards() {
    document.querySelectorAll('[data-projects]').forEach(function (el) {
      var cols = el.getAttribute('data-projects') || '4';
      var exclude = el.getAttribute('data-exclude');
      var onlyAvail = el.hasAttribute('data-available');
      var list = P.filter(function (p) { return p.id !== exclude && !(onlyAvail && p.sold); });
      el.className = 'grid cols' + cols;
      el.innerHTML = list.map(function (p) {
        return '<article class="card' + (p.sold ? ' sold' : '') + '">' +
          (p.sold ? '<span class="badge">' + t('badge_sold') + '</span>' : '') +
          ph(p.img + '_1.png', 'r43', p.name) +
          '<div class="body"><h3>' + esc(p.name) + '</h3>' +
          '<div class="meta">' + (p.dev ? t('by') + ' ' + esc(p.dev) + ' · ' : '') + esc(p.loc) + '</div>' +
          '<div class="meta">' + t(p.type) + ' · ' + (p.sold ? t('status_sold') : t('status_avail')) + '</div>' +
          '<a class="link stretch" href="' + p.file + '">' + t('cta_explore_project') + ' →</a></div></article>';
      }).join('');
    });
  }

  /* ---------- Enquiry form (sends to WhatsApp) ---------- */
  function renderForms() {
    document.querySelectorAll('[data-enquiry]').forEach(function (el) {
      var preset = el.getAttribute('data-enquiry');
      var opts = '<option value="">' + t('f_notsure') + '</option>' + P.filter(function (p) { return !p.sold; }).map(function (p) {
        return '<option value="' + esc(p.name) + '"' + (preset === p.id ? ' selected' : '') + '>' + esc(p.name) + '</option>';
      }).join('');
      el.innerHTML =
        '<form class="form" novalidate>' +
        '<div class="row2"><div class="field"><label for="n' + preset + '">' + t('f_name') + ' *</label><input id="n' + preset + '" name="name" autocomplete="name" required></div>' +
        '<div class="field"><label for="p' + preset + '">' + t('f_phone') + ' *</label><input id="p' + preset + '" name="phone" type="tel" autocomplete="tel" inputmode="tel" required></div></div>' +
        '<div class="field"><label for="e' + preset + '">' + t('f_email') + '</label><input id="e' + preset + '" name="email" type="email" autocomplete="email"></div>' +
        '<div class="row2"><div class="field"><label for="j' + preset + '">' + t('f_project') + '</label><select id="j' + preset + '" name="project">' + opts + '</select></div>' +
        '<div class="field"><label for="d' + preset + '">' + t('f_date') + '</label><input id="d' + preset + '" name="date" type="date"></div></div>' +
        '<div class="field"><label for="m' + preset + '">' + t('f_msg') + '</label><textarea id="m' + preset + '" name="message"></textarea></div>' +
        '<div class="msg" role="alert" aria-live="polite"></div>' +
        '<button class="btn plum" type="submit">' + t('f_submit') + '</button>' +
        '<p class="note">' + t('f_priv').replace(/(Privacy & Terms|गोपनीयता और शर्तें|గోప్యత & నిబంధనలు)/, '<a href="privacy-terms.html">$1</a>') + '</p></form>';
      el.querySelector('form').addEventListener('submit', function (ev) {
        ev.preventDefault();
        var f = ev.target, box = f.querySelector('.msg');
        var name = f.name.value.trim(), phone = f.phone.value.trim(), email = f.email.value.trim();
        var digits = phone.replace(/\D/g, '');
        box.className = 'msg';
        if (!name) { box.className = 'msg err'; box.textContent = t('err_name'); f.name.focus(); return; }
        if (digits.length < 10 || digits.length > 13) { box.className = 'msg err'; box.textContent = t('err_phone'); f.phone.focus(); return; }
        if (email && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) { box.className = 'msg err'; box.textContent = t('err_email'); f.email.focus(); return; }
        var lines = ['Hi Sithara Properties, I would like to enquire.', 'Name: ' + name, 'Phone: ' + phone];
        if (email) lines.push('Email: ' + email);
        lines.push('Project: ' + (f.project.value || 'Not sure yet'));
        if (f.date.value) lines.push('Preferred visit date: ' + f.date.value);
        if (f.message.value.trim()) lines.push('Message: ' + f.message.value.trim());
        box.className = 'msg ok'; box.textContent = t('ok_msg');
        window.open(wa(lines.join('\n')), '_blank', 'noopener');
      });
    });
  }

  /* ---------- Project detail page ---------- */
  function renderProjectPage() {
    var el = document.getElementById('project-page');
    if (!el) return;
    var id = document.body.getAttribute('data-project');
    var p = P.filter(function (x) { return x.id === id; })[0];
    if (!p) return;
    var tbc = t('tbc');
    var facts = [
      ['fl_dev', p.dev ? esc(p.dev) : tbc], ['fl_loc', esc(p.loc)], ['fl_type', t(p.type)],
      ['fl_status', p.sold ? t('status_sold') : t('status_avail')], ['fl_config', tbc], ['fl_rera', t('rera_val')]
    ].map(function (f) { return '<div class="fact"><dt>' + t(f[0]) + '</dt><dd>' + f[1] + '</dd></div>'; }).join('');
    var faqKeys = p.sold ? [1, 4, 5] : [1, 2, 3, 4, 5];
    var faq = faqKeys.map(function (n) { return '<details><summary>' + t('q' + n) + '</summary><p>' + t('a' + n) + '</p></details>'; }).join('');
    var gallery = '';
    for (var i = 1; i <= 5; i++) gallery += ph(p.img + '_' + i + '.png', 'r43', p.name + ' ' + i);
    var enqMsg = 'Hi Sithara Properties, I would like to know more about ' + p.name + '.';

    el.innerHTML =
      '<section class="hero small">' + ph(p.img + '_hero.png', 'r169', p.name) +
      '<div class="wrap"><div class="crumbs"><a href="projects.html">' + t('nav_projects') + '</a> / ' + esc(p.name) + '</div>' +
      '<span class="eyebrow">' + esc(p.loc) + '</span><h1>' + esc(p.name) + '</h1>' +
      '<p class="sub">' + (p.dev ? t('by') + ' ' + esc(p.dev) + ' · ' : '') + t(p.type) + '</p>' +
      '<div class="cta">' + (p.sold ? '<a class="btn" href="projects.html">' + t('other_proj') + '</a>' :
        '<a class="btn" href="' + wa(enqMsg) + '" target="_blank" rel="noopener">' + t('cta_enquire') + '</a>' +
        '<a class="btn outline" href="' + wa('Hi Sithara Properties, I would like to book a site visit for ' + p.name + '.') + '" target="_blank" rel="noopener">' + t('cta_visit') + '</a>') +
      '</div></div></section>' +

      (p.sold ? '<section class="section ivory"><div class="wrap"><div class="panel"><h3>' + t('sold_title') + '</h3><p>' + t('sold_txt') + '</p></div></div></section>' : '') +

      '<section class="section"><div class="wrap"><div class="sec-head"><h2>' + t('pp_overview') + '</h2></div><dl class="facts">' + facts + '</dl></div></section>' +
      '<section class="section ivory"><div class="wrap"><div class="sec-head"><h2>' + t('pp_gallery') + '</h2><p>' + t('gal_note') + '</p></div><div class="gallery">' + gallery + '</div></div></section>' +
      '<section class="section"><div class="wrap two"><div><div class="sec-head" style="text-align:left"><h2>' + t('pp_plans') + '</h2></div><div class="plan"><p>' + t('plans_ph') + '</p></div></div>' +
      '<div><div class="sec-head" style="text-align:left"><h2>' + t('pp_amen') + '</h2></div><div class="plan"><p>' + t('amen_ph') + '</p></div></div></div></section>' +
      '<section class="section ivory"><div class="wrap two"><div class="panel"><h3>' + t('pp_loc') + '</h3><p><strong>' + esc(p.loc) + '</strong></p><p style="margin-top:10px">' + t('loc_ph') + '</p></div>' +
      (p.sold ? '' : '<div class="panel"><h3>' + t('pp_price') + '</h3><p>' + t('price_txt') + '</p><p style="margin-top:14px"><a class="btn plum sm" href="' + wa('Hi Sithara Properties, please share the latest availability and pricing for ' + p.name + '.') + '" target="_blank" rel="noopener">' + t('cta_enquire') + '</a></p></div>') +
      '</div></section>' +
      '<section class="section"><div class="wrap" style="max-width:820px"><div class="sec-head"><h2>' + t('pp_faq') + '</h2></div>' + faq + '</div></section>' +
      (p.sold ?
        '<section class="section ivory"><div class="wrap"><div class="sec-head"><h2>' + t('other_proj') + '</h2></div><div data-projects="3" data-exclude="orange"></div></div></section>' :
        '<section class="section dark"><div class="wrap enq-grid"><div><h2>' + t('pp_enq') + '</h2><p style="opacity:.85">' + t('enq_text') + '</p></div><div data-enquiry="' + p.id + '"></div></div></section>');
  }

  /* ---------- Amenities strip (names/icons from Gayatri's mockup; edit AMEN to change) ---------- */
  var AMEN = [
    ['am1', '<path d="M4 28V12l12-8 12 8v16M4 28h24M12 28V19h8v9M16 4v4"/>'],
    ['am2', '<path d="M4 22c3 0 3-2 6-2s3 2 6 2 3-2 6-2 3 2 6 2M4 28c3 0 3-2 6-2s3 2 6 2 3-2 6-2 3 2 6 2M11 18V7a3 3 0 0 1 6 0M20 18V7a3 3 0 0 1 6 0M11 11h9"/>'],
    ['am3', '<path d="M16 30V18M16 18c-6 0-9-4-9-8 0-5 4-8 9-8s9 3 9 8c0 4-3 8-9 8zM16 22l-4-3M16 24l5-4"/>'],
    ['am4', '<path d="M5 29V5h22v24M5 8h22M10 8v8M22 8v8M8 20h4v3H8zM20 20h4v3h-4z"/>'],
    ['am5', '<circle cx="16" cy="16" r="12"/><path d="M16 4v24M4 16h24M7 7c4 3 4 15 0 18M25 7c-4 3-4 15 0 18"/>'],
    ['am6', '<path d="M16 28c-6 0-11-4-12-10 5 0 9 2 12 6 3-4 7-6 12-6-1 6-6 10-12 10zM16 24C12 20 12 12 16 5c4 7 4 15 0 19z"/>']
  ];
  function renderAmenities() {
    document.querySelectorAll('[data-amenities]').forEach(function (el) {
      el.innerHTML = '<div class="amen-strip">' + AMEN.map(function (a) {
        return '<div class="amen"><svg viewBox="0 0 32 32" aria-hidden="true">' + a[1] + '</svg><span>' + t(a[0]) + '</span></div>';
      }).join('') + '</div>' +
        '<div class="amen-banner">' + ph('amenities.png', 'r169', '') + '</div>' +
        '<p class="note" style="text-align:center;margin-top:12px">' + t('amen_note') + '</p>';
      var b = el.querySelector('.amen-banner .ph'); if (b) { b.style.height = '100%'; b.style.aspectRatio = 'auto'; }
    });
  }

  /* ---------- Gallery & location pages ---------- */
  function renderGallery() {
    var el = document.querySelector('[data-gallery]');
    if (!el) return;
    el.innerHTML = P.filter(function (p) { return !p.sold; }).map(function (p) {
      var g = '';
      for (var i = 1; i <= 4; i++) g += '<figure>' + ph(p.img + '_' + i + '.png', 'r43', p.name + ' ' + i) + '<figcaption class="cap">' + esc(p.name) + ' · ' + t('img_illus') + '</figcaption></figure>';
      return '<div style="margin-bottom:48px"><h3 style="font-size:26px;margin-bottom:6px"><a href="' + p.file + '" style="text-decoration:none">' + esc(p.name) + '</a></h3><div class="rule"></div><div class="grid cols4">' + g + '</div></div>';
    }).join('');
  }
  function renderLocations() {
    var el = document.querySelector('[data-locations]');
    if (!el) return;
    el.innerHTML = '<div class="grid cols2">' + P.map(function (p) {
      var q = encodeURIComponent(p.loc.replace(', Hyderabad', '') + ' Hyderabad');
      return '<div class="panel"><h3>' + esc(p.name) + '</h3><p><strong>' + esc(p.loc) + '</strong></p><p style="margin:10px 0 14px">' + t('map_note') + '</p>' +
        '<a class="btn plum sm" href="https://www.google.com/maps/search/?api=1&query=' + q + '" target="_blank" rel="noopener">' + t('open_maps') + '</a> ' +
        '<a class="link" style="margin-left:12px" href="' + p.file + '">' + t('cta_explore_project') + ' →</a></div>';
    }).join('') + '</div>';
  }

  /* ---------- Hero slider (uses hero.png, hero_2.png, hero_3.png — whichever exist) ---------- */
  var heroTimer = null;
  function initHero() {
    var box = document.getElementById('hero-slides');
    if (!box || box.getAttribute('data-ready')) return;
    box.setAttribute('data-ready', '1');
    var files = ['hero.png', 'hero_2.png', 'hero_3.png'], found = [], pending = files.length;
    files.forEach(function (f, i) {
      var im = new Image();
      im.onload = function () { found[i] = f; done(); };
      im.onerror = function () { done(); };
      im.src = 'images/' + f;
    });
    function done() {
      if (--pending) return;
      var ok = found.filter(Boolean);
      if (!ok.length) return;
      var hero = box.parentNode, idx = 0;
      box.innerHTML = '';
      ok.forEach(function (f, i) {
        var im = document.createElement('img'); im.src = 'images/' + f; im.alt = ''; im.className = 'slide' + (i === 0 ? ' on' : ''); box.appendChild(im);
      });
      if (ok.length < 2) return;
      var dots = document.createElement('div'); dots.className = 'hero-dots';
      var nx = document.createElement('button'); nx.className = 'hero-next'; nx.setAttribute('aria-label', 'Next image'); nx.textContent = '→';
      var slides = box.querySelectorAll('.slide');
      function go(n) {
        idx = (n + ok.length) % ok.length;
        slides.forEach(function (s, i) { s.classList.toggle('on', i === idx); });
        dots.querySelectorAll('button').forEach(function (d, i) { d.classList.toggle('on', i === idx); });
      }
      ok.forEach(function (f, i) {
        var d = document.createElement('button'); d.setAttribute('aria-label', 'Slide ' + (i + 1)); if (i === 0) d.className = 'on';
        d.onclick = function () { go(i); restart(); }; dots.appendChild(d);
      });
      nx.onclick = function () { go(idx + 1); restart(); };
      hero.appendChild(dots); hero.appendChild(nx);
      function restart() {
        clearInterval(heroTimer);
        if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) heroTimer = setInterval(function () { go(idx + 1); }, 6500);
      }
      restart();
    }
  }

  /* ---------- Language ---------- */
  function applyStatic() {
    document.documentElement.lang = lang;
    document.querySelectorAll('[data-i18n]').forEach(function (n) { n.textContent = t(n.getAttribute('data-i18n')); });
    document.querySelectorAll('[data-i18n-href]').forEach(function (n) { /* reserved */ });
    document.querySelectorAll('[data-wa]').forEach(function (n) { n.href = wa(n.getAttribute('data-wa')); n.target = '_blank'; n.rel = 'noopener'; });
  }

  function mount() {
    renderHeader();
    renderProjectPage();   // must run before cards/forms so nested placeholders exist
    renderCards();
    renderAmenities();
    renderGallery();
    renderLocations();
    renderForms();
    renderFooter();
    applyStatic();
    initHero();
  }

  function setLang(l) {
    lang = l;
    try { localStorage.setItem('sithara_lang', l); } catch (e) {}
    mount();
  }

  document.addEventListener('DOMContentLoaded', function () {
    mount();
    window.addEventListener('scroll', function () {
      var h = document.getElementById('hdr');
      if (h) h.classList.toggle('shrink', window.scrollY > 40);
    }, { passive: true });
  });
})();
