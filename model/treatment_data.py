"""
Treatment/solution database for AgriCare.
Keys MUST exactly match the folder/class names from class_names.json
(these come straight from the dataset's folder names).

Each entry has English text (status, cause, treatment) and Hindi text
(name_hi, cause_hi, treatment_hi). The Hindi status is looked up from
STATUS_HI below inside get_treatment().
"""

# English status -> Hindi status
STATUS_HI = {
    "Healthy": "स्वस्थ (कोई रोग नहीं)",
    "Disease": "रोग",
    "Disease (serious)": "गंभीर रोग",
    "Disease (viral)": "वायरस से होने वाला रोग",
    "Nutrient deficiency (not a disease)": "पोषक तत्वों की कमी (रोग नहीं)",
    "Pest damage": "कीट से नुकसान",
    "Unknown": "अज्ञात",
}

TREATMENT_DB = {
    "healthy_maize": {
        "status": "Healthy", "cause": "No disease detected.",
        "treatment": "No treatment needed. Continue regular monitoring and good field hygiene.",
        "name_hi": "मक्का (स्वस्थ)",
        "cause_hi": "कोई रोग नहीं मिला।",
        "treatment_hi": "इलाज की ज़रूरत नहीं। नियमित निगरानी करते रहें और खेत की साफ़-सफ़ाई रखें।",
    },
    "Cashew red rust": {
        "status": "Disease", "cause": "Algal pathogen (Cephaleuros virescens).",
        "treatment": "Spray copper-based fungicide. Prune to improve air circulation and reduce humidity around leaves.",
        "name_hi": "काजू – लाल रतुआ (रेड रस्ट)",
        "cause_hi": "शैवाल (एल्गी) से होने वाला रोग (Cephaleuros virescens)।",
        "treatment_hi": "तांबे (कॉपर) वाली फफूंदनाशक दवा का छिड़काव करें। पेड़ की कटाई-छँटाई करें ताकि हवा आती-जाती रहे और पत्तियों के आसपास नमी कम हो।",
    },
    "Citrus Black spot": {
        "status": "Disease", "cause": "Fungal infection (Phyllosticta citricarpa).",
        "treatment": "Apply copper-based fungicide. Remove and destroy fallen leaves and fruit to reduce spread.",
        "name_hi": "नींबू वर्गीय फल – काला धब्बा रोग",
        "cause_hi": "फफूंद का संक्रमण (Phyllosticta citricarpa)।",
        "treatment_hi": "कॉपर वाली फफूंदनाशक दवा छिड़कें। गिरी हुई पत्तियाँ और फल इकट्ठा करके नष्ट कर दें ताकि रोग न फैले।",
    },
    "Sugarcane Brown Spot": {
        "status": "Disease", "cause": "Fungal infection (Cercospora longipes).",
        "treatment": "Apply Mancozeb-based fungicide. Use resistant varieties and avoid waterlogged fields.",
        "name_hi": "गन्ना – भूरा धब्बा रोग",
        "cause_hi": "फफूंद का संक्रमण (Cercospora longipes)।",
        "treatment_hi": "मैन्कोज़ेब वाली फफूंदनाशक दवा छिड़कें। रोग-प्रतिरोधी किस्में लगाएँ और खेत में पानी जमा न होने दें।",
    },
    "healthy_cashew": {
        "status": "Healthy", "cause": "No disease detected.",
        "treatment": "No treatment needed. Maintain regular care.",
        "name_hi": "काजू (स्वस्थ)",
        "cause_hi": "कोई रोग नहीं मिला।",
        "treatment_hi": "इलाज की ज़रूरत नहीं। नियमित देखभाल करते रहें।",
    },
    "Potato Late_Blight": {
        "status": "Disease (serious)", "cause": "Fungal infection (Phytophthora infestans).",
        "treatment": "Apply Mancozeb or Metalaxyl fungicide immediately. Remove infected plants and avoid overhead irrigation.",
        "name_hi": "आलू – पछेती झुलसा रोग (लेट ब्लाइट)",
        "cause_hi": "फफूंद का संक्रमण (Phytophthora infestans)।",
        "treatment_hi": "तुरंत मैन्कोज़ेब या मेटालैक्सिल वाली फफूंदनाशक दवा छिड़कें। बीमार पौधे निकालकर नष्ट करें और ऊपर से पानी देने (फव्वारा सिंचाई) से बचें।",
    },
    "Soyabean Healthy": {
        "status": "Healthy", "cause": "No disease detected.",
        "treatment": "No treatment needed.",
        "name_hi": "सोयाबीन (स्वस्थ)",
        "cause_hi": "कोई रोग नहीं मिला।",
        "treatment_hi": "इलाज की ज़रूरत नहीं।",
    },
    "Rice___Brown_Spot": {
        "status": "Disease", "cause": "Fungal infection (Bipolaris oryzae).",
        "treatment": "Apply Mancozeb fungicide. Ensure balanced potassium fertilization and use certified seeds.",
        "name_hi": "धान – भूरा धब्बा रोग",
        "cause_hi": "फफूंद का संक्रमण (Bipolaris oryzae)।",
        "treatment_hi": "मैन्कोज़ेब फफूंदनाशक छिड़कें। पोटाश खाद संतुलित मात्रा में दें और प्रमाणित बीज ही इस्तेमाल करें।",
    },
    "leaf blight_tomato": {
        "status": "Disease", "cause": "Fungal blight (early/late blight complex).",
        "treatment": "Apply Chlorothalonil or Mancozeb fungicide. Remove affected leaves and rotate crops yearly.",
        "name_hi": "टमाटर – पत्ती झुलसा रोग (ब्लाइट)",
        "cause_hi": "फफूंद से होने वाला झुलसा रोग (अगेती/पछेती झुलसा)।",
        "treatment_hi": "क्लोरोथैलोनिल या मैन्कोज़ेब फफूंदनाशक छिड़कें। बीमार पत्तियाँ तोड़कर हटा दें और हर साल फसल-चक्र बदलें।",
    },
    "Sugarcane Healthy Leaves": {
        "status": "Healthy", "cause": "No disease detected.",
        "treatment": "No treatment needed.",
        "name_hi": "गन्ना (स्वस्थ पत्तियाँ)",
        "cause_hi": "कोई रोग नहीं मिला।",
        "treatment_hi": "इलाज की ज़रूरत नहीं।",
    },
    "Cotton Bacterial Blight": {
        "status": "Disease", "cause": "Bacterial infection (Xanthomonas).",
        "treatment": "Use resistant varieties. Spray copper-based bactericide and avoid overhead irrigation.",
        "name_hi": "कपास – जीवाणु झुलसा रोग",
        "cause_hi": "जीवाणु (बैक्टीरिया) का संक्रमण (Xanthomonas)।",
        "treatment_hi": "रोग-प्रतिरोधी किस्में लगाएँ। कॉपर वाली जीवाणुनाशक दवा छिड़कें और ऊपर से पानी देने से बचें।",
    },
    "Papaya RingSpot": {
        "status": "Disease (viral)", "cause": "Papaya Ringspot Virus, spread by aphids.",
        "treatment": "No cure available. Remove infected plants, control aphid vectors, and plant resistant/tolerant varieties.",
        "name_hi": "पपीता – रिंगस्पॉट (छल्ले जैसे धब्बे) वायरस रोग",
        "cause_hi": "पपीता रिंगस्पॉट वायरस, जो माहू (एफिड) कीट से फैलता है।",
        "treatment_hi": "इस रोग का कोई इलाज नहीं है। बीमार पौधे उखाड़कर नष्ट करें, माहू कीट पर नियंत्रण रखें और सहनशील/प्रतिरोधी किस्में लगाएँ।",
    },
    "Groundnut healthy leaf": {
        "status": "Healthy", "cause": "No disease detected.",
        "treatment": "No treatment needed.",
        "name_hi": "मूँगफली (स्वस्थ पत्ती)",
        "cause_hi": "कोई रोग नहीं मिला।",
        "treatment_hi": "इलाज की ज़रूरत नहीं।",
    },
    "Chili Healthy Leaf": {
        "status": "Healthy", "cause": "No disease detected.",
        "treatment": "No treatment needed.",
        "name_hi": "मिर्च (स्वस्थ पत्ती)",
        "cause_hi": "कोई रोग नहीं मिला।",
        "treatment_hi": "इलाज की ज़रूरत नहीं।",
    },
    "Wheat___Brown_Rust": {
        "status": "Disease", "cause": "Fungal infection (Puccinia triticina).",
        "treatment": "Apply Propiconazole-based fungicide. Use resistant varieties and ensure timely sowing.",
        "name_hi": "गेहूँ – भूरा रतुआ",
        "cause_hi": "फफूंद का संक्रमण (Puccinia triticina)।",
        "treatment_hi": "प्रोपिकोनाज़ोल वाली फफूंदनाशक दवा छिड़कें। रोग-प्रतिरोधी किस्में लगाएँ और समय पर बुवाई करें।",
    },
    "Wheat___Yellow_Rust": {
        "status": "Disease", "cause": "Fungal infection (Puccinia striiformis).",
        "treatment": "Apply a triazole fungicide at early signs. Use resistant varieties and monitor fields regularly.",
        "name_hi": "गेहूँ – पीला रतुआ",
        "cause_hi": "फफूंद का संक्रमण (Puccinia striiformis)।",
        "treatment_hi": "शुरुआती लक्षण दिखते ही ट्राइएज़ोल वर्ग की फफूंदनाशक दवा छिड़कें। रोग-प्रतिरोधी किस्में लगाएँ और खेत की नियमित निगरानी करें।",
    },
    "Cassava brown spot": {
        "status": "Disease", "cause": "Fungal leaf spot.",
        "treatment": "Remove infected leaves. Apply copper-based fungicide and improve plant spacing for airflow.",
        "name_hi": "कसावा (टैपिओका) – भूरा धब्बा रोग",
        "cause_hi": "फफूंद से होने वाला पत्ती का धब्बा रोग।",
        "treatment_hi": "बीमार पत्तियाँ हटा दें। कॉपर वाली फफूंदनाशक दवा छिड़कें और पौधों के बीच दूरी रखें ताकि हवा आ-जा सके।",
    },
    "Papaya Healthy": {
        "status": "Healthy", "cause": "No disease detected.",
        "treatment": "No treatment needed.",
        "name_hi": "पपीता (स्वस्थ)",
        "cause_hi": "कोई रोग नहीं मिला।",
        "treatment_hi": "इलाज की ज़रूरत नहीं।",
    },
    "Wheat___Healthy": {
        "status": "Healthy", "cause": "No disease detected.",
        "treatment": "No treatment needed.",
        "name_hi": "गेहूँ (स्वस्थ)",
        "cause_hi": "कोई रोग नहीं मिला।",
        "treatment_hi": "इलाज की ज़रूरत नहीं।",
    },
    "Papaya BacterialSpot": {
        "status": "Disease", "cause": "Bacterial infection.",
        "treatment": "Spray copper-based bactericide. Avoid overhead watering and remove infected fruit/leaves.",
        "name_hi": "पपीता – जीवाणु धब्बा रोग",
        "cause_hi": "जीवाणु (बैक्टीरिया) का संक्रमण।",
        "treatment_hi": "कॉपर वाली जीवाणुनाशक दवा छिड़कें। ऊपर से पानी देने से बचें और बीमार फल व पत्तियाँ हटा दें।",
    },
    "Chilli White spot": {
        "status": "Disease", "cause": "Fungal/bacterial leaf spot.",
        "treatment": "Apply Mancozeb fungicide. Avoid overcrowding plants and clear plant debris regularly.",
        "name_hi": "मिर्च – सफ़ेद धब्बा रोग",
        "cause_hi": "फफूंद/जीवाणु से होने वाला पत्ती का धब्बा रोग।",
        "treatment_hi": "मैन्कोज़ेब फफूंदनाशक छिड़कें। पौधों को ज़्यादा घना न लगाएँ और खेत से पौधों का कचरा नियमित रूप से साफ़ करें।",
    },
    "septoria leaf spot_tomato": {
        "status": "Disease", "cause": "Fungal infection (Septoria lycopersici).",
        "treatment": "Remove lower infected leaves. Apply Chlorothalonil fungicide and mulch to prevent soil splash onto leaves.",
        "name_hi": "टमाटर – सेप्टोरिया पत्ती धब्बा रोग",
        "cause_hi": "फफूंद का संक्रमण (Septoria lycopersici)।",
        "treatment_hi": "नीचे की बीमार पत्तियाँ तोड़ दें। क्लोरोथैलोनिल फफूंदनाशक छिड़कें और मल्चिंग करें ताकि मिट्टी के छींटे पत्तियों पर न पड़ें।",
    },
    "Groundnut late leaf spot": {
        "status": "Disease", "cause": "Fungal infection (Phaeoisariopsis personata).",
        "treatment": "Apply Chlorothalonil or Mancozeb fungicide. Practice crop rotation and use resistant varieties.",
        "name_hi": "मूँगफली – पछेती पत्ती धब्बा रोग (टिक्का रोग)",
        "cause_hi": "फफूंद का संक्रमण (Phaeoisariopsis personata)।",
        "treatment_hi": "क्लोरोथैलोनिल या मैन्कोज़ेब फफूंदनाशक छिड़कें। फसल-चक्र अपनाएँ और रोग-प्रतिरोधी किस्में लगाएँ।",
    },
    "Grape___healthy": {
        "status": "Healthy", "cause": "No disease detected.",
        "treatment": "No treatment needed.",
        "name_hi": "अंगूर (स्वस्थ)",
        "cause_hi": "कोई रोग नहीं मिला।",
        "treatment_hi": "इलाज की ज़रूरत नहीं।",
    },
    "Grape___Black_rot": {
        "status": "Disease", "cause": "Fungal infection (Guignardia bidwellii).",
        "treatment": "Remove mummified fruit from the vine. Apply Mancozeb fungicide during the growing season.",
        "name_hi": "अंगूर – काला सड़न रोग (ब्लैक रॉट)",
        "cause_hi": "फफूंद का संक्रमण (Guignardia bidwellii)।",
        "treatment_hi": "बेल पर सूखे-सिकुड़े (ममी बने) फल हटा दें। बढ़वार के मौसम में मैन्कोज़ेब फफूंदनाशक छिड़कें।",
    },
    "Chilli Nutrition Deficiency": {
        "status": "Nutrient deficiency (not a disease)", "cause": "Imbalanced soil nutrients.",
        "treatment": "Apply balanced NPK fertilizer. Get a soil test done and supplement micronutrients (e.g., magnesium, zinc) as needed.",
        "name_hi": "मिर्च – पोषक तत्वों की कमी",
        "cause_hi": "मिट्टी में पोषक तत्वों का असंतुलन।",
        "treatment_hi": "संतुलित NPK खाद दें। मिट्टी की जाँच करवाएँ और ज़रूरत हो तो सूक्ष्म पोषक तत्व (जैसे मैग्नीशियम, ज़िंक) दें।",
    },
    "Soyabean Caterpillar": {
        "status": "Pest damage", "cause": "Caterpillar/larval feeding.",
        "treatment": "Apply an appropriate insecticide (e.g., Chlorantraniliprole) or a Bt-based biological control. Monitor fields regularly.",
        "name_hi": "सोयाबीन – इल्ली (सुंडी) का नुकसान",
        "cause_hi": "इल्ली (सुंडी/लार्वा) द्वारा पत्तियाँ खाना।",
        "treatment_hi": "उचित कीटनाशक (जैसे क्लोरेंट्रानिलिप्रोल) या Bt आधारित जैविक दवा का इस्तेमाल करें। खेत की नियमित निगरानी करें।",
    },
    "Citrus canker": {
        "status": "Disease", "cause": "Bacterial infection (Xanthomonas citri).",
        "treatment": "Spray copper-based bactericide. Prune and destroy infected twigs; avoid field work during wet conditions.",
        "name_hi": "नींबू वर्गीय फल – कैंकर रोग",
        "cause_hi": "जीवाणु का संक्रमण (Xanthomonas citri)।",
        "treatment_hi": "कॉपर वाली जीवाणुनाशक दवा छिड़कें। बीमार टहनियाँ काटकर नष्ट करें और गीले मौसम में खेत में काम करने से बचें।",
    },
    "healthy_tomato": {
        "status": "Healthy", "cause": "No disease detected.",
        "treatment": "No treatment needed.",
        "name_hi": "टमाटर (स्वस्थ)",
        "cause_hi": "कोई रोग नहीं मिला।",
        "treatment_hi": "इलाज की ज़रूरत नहीं।",
    },
    "Groundnut nutrition deficiency": {
        "status": "Nutrient deficiency (not a disease)", "cause": "Imbalanced soil nutrients (often calcium/boron).",
        "treatment": "Apply balanced fertilization based on a soil test; supplement calcium/boron if deficient.",
        "name_hi": "मूँगफली – पोषक तत्वों की कमी",
        "cause_hi": "मिट्टी में पोषक तत्वों का असंतुलन (अक्सर कैल्शियम/बोरॉन की कमी)।",
        "treatment_hi": "मिट्टी की जाँच के आधार पर संतुलित खाद दें; कमी हो तो कैल्शियम/बोरॉन दें।",
    },
    "Cotton Healthy Leaf": {
        "status": "Healthy", "cause": "No disease detected.",
        "treatment": "No treatment needed.",
        "name_hi": "कपास (स्वस्थ पत्ती)",
        "cause_hi": "कोई रोग नहीं मिला।",
        "treatment_hi": "इलाज की ज़रूरत नहीं।",
    },
    "Cassava mosaic": {
        "status": "Disease (viral)", "cause": "Cassava Mosaic Virus, spread by whiteflies.",
        "treatment": "No cure available. Use virus-free planting material, control whitefly vectors, and remove infected plants.",
        "name_hi": "कसावा – मोज़ेक वायरस रोग",
        "cause_hi": "कसावा मोज़ेक वायरस, जो सफ़ेद मक्खी से फैलता है।",
        "treatment_hi": "इस रोग का कोई इलाज नहीं है। वायरस-मुक्त रोपण सामग्री लगाएँ, सफ़ेद मक्खी पर नियंत्रण रखें और बीमार पौधे हटा दें।",
    },
    "Maize streak virus": {
        "status": "Disease (viral)", "cause": "Maize Streak Virus, spread by leafhoppers.",
        "treatment": "Use resistant varieties, control leafhopper vectors, and plant early to avoid peak vector season.",
        "name_hi": "मक्का – स्ट्रीक वायरस रोग (धारीदार पत्ती रोग)",
        "cause_hi": "मक्का स्ट्रीक वायरस, जो लीफहॉपर (फुदका) कीट से फैलता है।",
        "treatment_hi": "रोग-प्रतिरोधी किस्में लगाएँ, लीफहॉपर कीट पर नियंत्रण रखें और जल्दी बुवाई करें ताकि कीटों के ज़्यादा प्रकोप वाला मौसम बच जाए।",
    },
    "Cashew leaf miner": {
        "status": "Pest damage", "cause": "Leaf-mining insect larvae.",
        "treatment": "Apply a systemic insecticide. Prune and destroy affected leaves; encourage natural predators.",
        "name_hi": "काजू – पत्ती सुरंगक कीट (लीफ माइनर)",
        "cause_hi": "पत्तियों के अंदर सुरंग बनाने वाले कीट की इल्लियाँ।",
        "treatment_hi": "सिस्टमिक कीटनाशक का इस्तेमाल करें। प्रभावित पत्तियाँ काटकर नष्ट करें और प्राकृतिक शत्रु कीटों को बढ़ावा दें।",
    },
    "Potato Healthy": {
        "status": "Healthy", "cause": "No disease detected.",
        "treatment": "No treatment needed.",
        "name_hi": "आलू (स्वस्थ)",
        "cause_hi": "कोई रोग नहीं मिला।",
        "treatment_hi": "इलाज की ज़रूरत नहीं।",
    },
    "Rice___Leaf_Blast": {
        "status": "Disease (serious)", "cause": "Fungal infection (Magnaporthe oryzae).",
        "treatment": "Apply Tricyclazole fungicide. Avoid excess nitrogen fertilization and use resistant varieties.",
        "name_hi": "धान – पत्ती झोंका रोग (ब्लास्ट)",
        "cause_hi": "फफूंद का संक्रमण (Magnaporthe oryzae)।",
        "treatment_hi": "ट्राइसाइक्लाज़ोल फफूंदनाशक छिड़कें। नाइट्रोजन खाद ज़्यादा न दें और रोग-प्रतिरोधी किस्में लगाएँ।",
    },
    "Soyabean Diabrotica speciosa": {
        "status": "Pest damage", "cause": "Beetle infestation (Diabrotica speciosa).",
        "treatment": "Apply an appropriate insecticide. Practice crop rotation and monitor fields regularly.",
        "name_hi": "सोयाबीन – डायब्रोटिका भृंग (बीटल) का नुकसान",
        "cause_hi": "डायब्रोटिका स्पेशियोसा भृंग (बीटल) का प्रकोप।",
        "treatment_hi": "उचित कीटनाशक का इस्तेमाल करें। फसल-चक्र अपनाएँ और खेत की नियमित निगरानी करें।",
    },
    "Citrus Healthy": {
        "status": "Healthy", "cause": "No disease detected.",
        "treatment": "No treatment needed.",
        "name_hi": "नींबू वर्गीय फल (स्वस्थ)",
        "cause_hi": "कोई रोग नहीं मिला।",
        "treatment_hi": "इलाज की ज़रूरत नहीं।",
    },
    "Rice___Healthy": {
        "status": "Healthy", "cause": "No disease detected.",
        "treatment": "No treatment needed.",
        "name_hi": "धान (स्वस्थ)",
        "cause_hi": "कोई रोग नहीं मिला।",
        "treatment_hi": "इलाज की ज़रूरत नहीं।",
    },
    "Sugarcane Grassy shoot": {
        "status": "Disease", "cause": "Phytoplasma infection.",
        "treatment": "Remove and destroy infected clumps. Use disease-free seed material and control leafhopper vectors.",
        "name_hi": "गन्ना – घासीय प्ररोह रोग (ग्रासी शूट)",
        "cause_hi": "फाइटोप्लाज़्मा का संक्रमण।",
        "treatment_hi": "बीमार झुंड (गुच्छे) उखाड़कर नष्ट करें। रोग-मुक्त बीज सामग्री इस्तेमाल करें और लीफहॉपर कीट पर नियंत्रण रखें।",
    },
    "Cotton Curl Virus": {
        "status": "Disease (viral)", "cause": "Cotton Leaf Curl Virus, spread by whiteflies.",
        "treatment": "No cure available. Control whitefly population, use resistant varieties, and remove infected plants.",
        "name_hi": "कपास – पत्ती मरोड़ वायरस रोग",
        "cause_hi": "कॉटन लीफ कर्ल वायरस, जो सफ़ेद मक्खी से फैलता है।",
        "treatment_hi": "इस रोग का कोई इलाज नहीं है। सफ़ेद मक्खी की संख्या नियंत्रित रखें, रोग-प्रतिरोधी किस्में लगाएँ और बीमार पौधे हटा दें।",
    },
    "healthy_cassava": {
        "status": "Healthy", "cause": "No disease detected.",
        "treatment": "No treatment needed.",
        "name_hi": "कसावा (स्वस्थ)",
        "cause_hi": "कोई रोग नहीं मिला।",
        "treatment_hi": "इलाज की ज़रूरत नहीं।",
    },
    "Grape___Leaf_blight": {
        "status": "Disease", "cause": "Fungal leaf blight.",
        "treatment": "Apply Mancozeb fungicide. Improve air circulation via pruning and remove infected leaves.",
        "name_hi": "अंगूर – पत्ती झुलसा रोग",
        "cause_hi": "फफूंद से होने वाला पत्ती का झुलसा रोग।",
        "treatment_hi": "मैन्कोज़ेब फफूंदनाशक छिड़कें। छँटाई करके हवा का आना-जाना बढ़ाएँ और बीमार पत्तियाँ हटा दें।",
    },
    "Potato Early_Blight": {
        "status": "Disease", "cause": "Fungal infection (Alternaria solani).",
        "treatment": "Apply Chlorothalonil or Mancozeb fungicide. Practice crop rotation and avoid overhead irrigation.",
        "name_hi": "आलू – अगेती झुलसा रोग (अर्ली ब्लाइट)",
        "cause_hi": "फफूंद का संक्रमण (Alternaria solani)।",
        "treatment_hi": "क्लोरोथैलोनिल या मैन्कोज़ेब फफूंदनाशक छिड़कें। फसल-चक्र अपनाएँ और ऊपर से पानी देने से बचें।",
    },
    "Maize leaf spot": {
        "status": "Disease", "cause": "Fungal leaf spot (e.g., Cercospora spp.).",
        "treatment": "Apply Mancozeb fungicide. Practice crop rotation and use resistant hybrid varieties.",
        "name_hi": "मक्का – पत्ती धब्बा रोग",
        "cause_hi": "फफूंद से होने वाला पत्ती का धब्बा रोग (जैसे Cercospora)।",
        "treatment_hi": "मैन्कोज़ेब फफूंदनाशक छिड़कें। फसल-चक्र अपनाएँ और रोग-प्रतिरोधी संकर किस्में लगाएँ।",
    },
}


def get_treatment(class_name: str) -> dict:
    """Look up treatment info for a predicted class name.

    Returns a dict with English keys (status, cause, treatment) and Hindi keys
    (name_hi, status_hi, cause_hi, treatment_hi).
    Falls back to a generic message if the class isn't found (shouldn't happen
    if class_names.json matches this dict's keys)."""
    info = TREATMENT_DB.get(class_name)
    if info is None:
        return {
            "status": "Unknown",
            "cause": "No information available for this class.",
            "treatment": "Please consult a local agricultural expert.",
            "name_hi": "अज्ञात",
            "status_hi": STATUS_HI["Unknown"],
            "cause_hi": "इस श्रेणी की कोई जानकारी उपलब्ध नहीं है।",
            "treatment_hi": "कृपया किसी स्थानीय कृषि विशेषज्ञ से सलाह लें।",
        }

    result = dict(info)
    result["status_hi"] = STATUS_HI.get(info["status"], info["status"])
    return result