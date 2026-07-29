import pandas as pd
import numpy as np
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Define states, cities, and water bodies (rivers and lakes)
# Format: (Water Body Name, Water Body Type, City/District, State)
water_bodies = [
    # Rivers (160 unique rivers)
    ("Ganga River", "River", "Varanasi", "Uttar Pradesh"),
    ("Yamuna River", "River", "Delhi", "Delhi"),
    ("Brahmaputra River", "River", "Guwahati", "Assam"),
    ("Godavari River", "River", "Rajahmundry", "Andhra Pradesh"),
    ("Krishna River", "River", "Vijayawada", "Andhra Pradesh"),
    ("Kaveri River", "River", "Tiruchirappalli", "Tamil Nadu"),
    ("Narmada River", "River", "Jabalpur", "Madhya Pradesh"),
    ("Tapi River", "River", "Surat", "Gujarat"),
    ("Mahanadi River", "River", "Cuttack", "Odisha"),
    ("Sabarmati River", "River", "Ahmedabad", "Gujarat"),
    ("Mahi River", "River", "Vadodara", "Gujarat"),
    ("Pennar River", "River", "Nellore", "Andhra Pradesh"),
    ("Tungabhadra River", "River", "Kurnool", "Andhra Pradesh"),
    ("Periyar River", "River", "Aluva", "Kerala"),
    ("Pamba River", "River", "Chengannur", "Kerala"),
    ("Bharathapuzha River", "River", "Shoranur", "Kerala"),
    ("Chaliyar River", "River", "Beypore", "Kerala"),
    ("Sharavati River", "River", "Honnavar", "Karnataka"),
    ("Netravati River", "River", "Mangaluru", "Karnataka"),
    ("Kabini River", "River", "Nanjangud", "Karnataka"),
    ("Hemavati River", "River", "Hassan", "Karnataka"),
    ("Arkavathy River", "River", "Kanakapura", "Karnataka"),
    ("Noyyal River", "River", "Coimbatore", "Tamil Nadu"),
    ("Bhavani River", "River", "Erode", "Tamil Nadu"),
    ("Amaravati River", "River", "Karur", "Tamil Nadu"),
    ("Vaigai River", "River", "Madurai", "Tamil Nadu"),
    ("Thamirabarani River", "River", "Tirunelveli", "Tamil Nadu"),
    ("Palar River", "River", "Vellore", "Tamil Nadu"),
    ("Ponniyar River", "River", "Cuddalore", "Tamil Nadu"),
    ("Vellar River", "River", "Chidambaram", "Tamil Nadu"),
    ("Manjra River", "River", "Bidar", "Karnataka"),
    ("Bhima River", "River", "Pandharpur", "Maharashtra"),
    ("Koyna River", "River", "Karad", "Maharashtra"),
    ("Ghaggar River", "River", "Patiala", "Punjab"),
    ("Chambal River", "River", "Kota", "Rajasthan"),
    ("Betwa River", "River", "Orchha", "Madhya Pradesh"),
    ("Ken River", "River", "Panna", "Madhya Pradesh"),
    ("Son River", "River", "Sidhi", "Madhya Pradesh"),
    ("Damodar River", "River", "Dhanbad", "Jharkhand"),
    ("Hooghly River", "River", "Kolkata", "West Bengal"),
    ("Gandak River", "River", "Hajipur", "Bihar"),
    ("Kosi River", "River", "Saharsa", "Bihar"),
    ("Teesta River", "River", "Jalpaiguri", "West Bengal"),
    ("Subarnarekha River", "River", "Jamshedpur", "Jharkhand"),
    ("Brahmani River", "River", "Rourkela", "Odisha"),
    ("Vamsadhara River", "River", "Srikakulam", "Andhra Pradesh"),
    ("Nagavali River", "River", "Vizianagaram", "Andhra Pradesh"),
    ("Barak River", "River", "Silchar", "Assam"),
    ("Manas River", "River", "Barpeta", "Assam"),
    ("Subansiri River", "River", "Lakhimpur", "Assam"),
    ("Dhansiri River", "River", "Golaghat", "Assam"),
    ("Kopili River", "River", "Nagaon", "Assam"),
    ("Barakar River", "River", "Koderma", "Jharkhand"),
    ("Kharkai River", "River", "Adityapur", "Jharkhand"),
    ("Kathajodi River", "River", "Cuttack", "Odisha"),
    ("Shivnath River", "River", "Durg", "Chhattisgarh"),
    ("Hasdeo River", "River", "Korba", "Chhattisgarh"),
    ("Rihand River", "River", "Surajpur", "Chhattisgarh"),
    ("Indravati River", "River", "Jagdalpur", "Chhattisgarh"),
    ("Vishwamitri River", "River", "Vadodara", "Gujarat"),
    ("Banas River", "River", "Palanpur", "Gujarat"),
    ("Beas River", "River", "Kullu", "Himachal Pradesh"),
    ("Chenab River", "River", "Ramban", "Jammu & Kashmir"),
    ("Ravi River", "River", "Chamba", "Himachal Pradesh"),
    ("Sutlej River", "River", "Rampur", "Himachal Pradesh"),
    ("Jhelum River", "River", "Srinagar", "Jammu & Kashmir"),
    ("Tawi River", "River", "Jammu", "Jammu & Kashmir"),
    ("Indus River", "River", "Leh", "Jammu & Kashmir"),
    ("Ramganga River", "River", "Bareilly", "Uttar Pradesh"),
    ("Gomti River", "River", "Lucknow", "Uttar Pradesh"),
    ("Sarayu River", "River", "Ayodhya", "Uttar Pradesh"),
    ("Bhagirathi River", "River", "Uttarkashi", "Uttarakhand"),
    ("Alaknanda River", "River", "Srinagar", "Uttarakhand"),
    ("Mandakini River", "River", "Rudraprayag", "Uttarakhand"),
    ("Sharda River", "River", "Lakhimpur Kheri", "Uttar Pradesh"),
    ("Tons River", "River", "Dehradun", "Uttarakhand"),
    ("Hindon River", "River", "Ghaziabad", "Uttar Pradesh"),
    ("Karmanasa River", "River", "Chandauli", "Uttar Pradesh"),
    ("Varuna River", "River", "Varanasi", "Uttar Pradesh"),
    ("Assi River", "River", "Varanasi", "Uttar Pradesh"),
    ("Rapti River", "River", "Gorakhpur", "Uttar Pradesh"),
    ("Ghaghara River", "River", "Ballia", "Uttar Pradesh"),
    ("Indravati River", "River", "Dantewada", "Chhattisgarh"),
    ("Baitarani River", "River", "Keonjhar", "Odisha"),
    ("Rushikulya River", "River", "Ganjam", "Odisha"),
    ("Daman Ganga River", "River", "Vapi", "Gujarat"),
    ("Zuari River", "River", "Vasco da Gama", "Goa"),
    ("Mandovi River", "River", "Panaji", "Goa"),
    ("Netravati River", "River", "Dharmasthala", "Karnataka"),
    ("Ulhas River", "River", "Kalyan", "Maharashtra"),
    ("Mula River", "River", "Pune", "Maharashtra"),
    ("Mutha River", "River", "Pune", "Maharashtra"),
    ("Panchganga River", "River", "Kolhapur", "Maharashtra"),
    ("Kalu River", "River", "Thane", "Maharashtra"),
    ("Amba River", "River", "Nagothane", "Maharashtra"),
    ("Kundalika River", "River", "Roha", "Maharashtra"),
    ("Savitri River", "River", "Mahad", "Maharashtra"),
    ("Vashishti River", "River", "Chiplun", "Maharashtra"),
    ("Shastri River", "River", "Sangameshwar", "Maharashtra"),
    ("Terekhol River", "River", "Sawantwadi", "Maharashtra"),
    ("Girna River", "River", "Jalgaon", "Maharashtra"),
    ("Purna River", "River", "Amravati", "Maharashtra"),
    ("Wardha River", "River", "Wardha", "Maharashtra"),
    ("Wainganga River", "River", "Bhandara", "Maharashtra"),
    ("Penganga River", "River", "Yavatmal", "Maharashtra"),
    ("Pranhita River", "River", "Gadchiroli", "Maharashtra"),
    ("Kolab River", "River", "Koraput", "Odisha"),
    ("Tel River", "River", "Kalahandi", "Odisha"),
    ("Brahmani River", "River", "Talcher", "Odisha"),
    ("Sankh River", "River", "Sundargarh", "Odisha"),
    ("Ib River", "River", "Jharsuguda", "Odisha"),
    ("Subarnarekha River", "River", "Balasore", "Odisha"),
    ("Budhabalanga River", "River", "Baripada", "Odisha"),
    ("Salandi River", "River", "Bhadrak", "Odisha"),
    ("Kangsabati River", "River", "Purulia", "West Bengal"),
    ("Shilabati River", "River", "Bankura", "West Bengal"),
    ("Dwarkeswar River", "River", "Hooghly", "West Bengal"),
    ("Mayurakshi River", "River", "Suri", "West Bengal"),
    ("Ajay River", "River", "Bolpur", "West Bengal"),
    ("Jalangi River", "River", "Krishnanagar", "West Bengal"),
    ("Churni River", "River", "Ranaghat", "West Bengal"),
    ("Ichamati River", "River", "Basirhat", "West Bengal"),
    ("Torsa River", "River", "Cooch Behar", "West Bengal"),
    ("Raidak River", "River", "Alipurduar", "West Bengal"),
    ("Jaldhaka River", "River", "Dhupguri", "West Bengal"),
    ("Kaljani River", "River", "Alipurduar", "West Bengal"),
    ("Mahananda River", "River", "Malda", "West Bengal"),
    ("Atrai River", "River", "Balurghat", "West Bengal"),
    ("Punarbhaba River", "River", "Dinajpur", "West Bengal"),
    ("Barakar River", "River", "Maithon", "Jharkhand"),
    ("North Koel River", "River", "Latehar", "Jharkhand"),
    ("South Koel River", "River", "Gumla", "Jharkhand"),
    ("Kharkai River", "River", "Saraikela", "Jharkhand"),
    ("Sanjay River", "River", "Chaibasa", "Jharkhand"),
    ("Banas River", "River", "Tonk", "Rajasthan"),
    ("Luni River", "River", "Balotra", "Rajasthan"),
    ("Ghaggar River", "River", "Hanumangarh", "Rajasthan"),
    ("Chambal River", "River", "Dholpur", "Rajasthan"),
    ("Kali Sindh River", "River", "Jhalawar", "Rajasthan"),
    ("Parbati River", "River", "Baran", "Rajasthan"),
    ("Jawai River", "River", "Jalore", "Rajasthan"),
    ("Som River", "River", "Dungarpur", "Rajasthan"),
    ("Jakham River", "River", "Pratapgarh", "Rajasthan"),
    ("Saraswati River", "River", "Patan", "Gujarat"),
    ("Banas River", "River", "Deesa", "Gujarat"),
    ("Rupen River", "River", "Mehsana", "Gujarat"),
    ("Bhader River", "River", "Jetpur", "Gujarat"),
    ("Shetrunji River", "River", "Palitana", "Gujarat"),
    ("Auranga River", "River", "Valsad", "Gujarat"),
    ("Par River", "River", "Vapi", "Gujarat"),
    ("Kolak River", "River", "Vapi", "Gujarat"),
    ("Sarayu River", "River", "Bageshwar", "Uttarakhand"),
    ("Kosi River", "River", "Almora", "Uttarakhand"),
    ("Kali River", "River", "Pithoragarh", "Uttarakhand"),
    ("Pindar River", "River", "Karnaprayag", "Uttarakhand"),
    ("Girthi Ganga River", "River", "Joshimath", "Uttarakhand"),
    ("Dhauliganga River", "River", "Tapovan", "Uttarakhand"),
    ("Rishi Ganga River", "River", "Raini", "Uttarakhand"),

    # Lakes (120 unique lakes)
    ("Dal Lake", "Lake", "Srinagar", "Jammu & Kashmir"),
    ("Wular Lake", "Lake", "Bandipora", "Jammu & Kashmir"),
    ("Nigeen Lake", "Lake", "Srinagar", "Jammu & Kashmir"),
    ("Mansar Lake", "Lake", "Samba", "Jammu & Kashmir"),
    ("Pangong Lake", "Lake", "Leh", "Jammu & Kashmir"),
    ("Tso Moriri", "Lake", "Leh", "Jammu & Kashmir"),
    ("Renuka Lake", "Lake", "Sirmaur", "Himachal Pradesh"),
    ("Rewalsar Lake", "Lake", "Mandi", "Himachal Pradesh"),
    ("Chandra Taal", "Lake", "Spiti", "Himachal Pradesh"),
    ("Prashar Lake", "Lake", "Mandi", "Himachal Pradesh"),
    ("Suraj Tal", "Lake", "Lahaul", "Himachal Pradesh"),
    ("Nainital Lake", "Lake", "Nainital", "Uttarakhand"),
    ("Bhimtal Lake", "Lake", "Nainital", "Uttarakhand"),
    ("Sattal Lake", "Lake", "Nainital", "Uttarakhand"),
    ("Naukuchiatal Lake", "Lake", "Nainital", "Uttarakhand"),
    ("Roopkund Lake", "Lake", "Chamoli", "Uttarakhand"),
    ("Pichola Lake", "Lake", "Udaipur", "Rajasthan"),
    ("Nakki Lake", "Lake", "Mount Abu", "Rajasthan"),
    ("Pushkar Lake", "Lake", "Ajmer", "Rajasthan"),
    ("Ana Sagar Lake", "Lake", "Ajmer", "Rajasthan"),
    ("Fateh Sagar Lake", "Lake", "Udaipur", "Rajasthan"),
    ("Sambhar Lake", "Lake", "Jaipur", "Rajasthan"),
    ("Jaisamand Lake", "Lake", "Udaipur", "Rajasthan"),
    ("Kankaria Lake", "Lake", "Ahmedabad", "Gujarat"),
    ("Nal Sarovar", "Lake", "Sanand", "Gujarat"),
    ("Hamirsar Lake", "Lake", "Bhuj", "Gujarat"),
    ("Thol Lake", "Lake", "Mehsana", "Gujarat"),
    ("Upper Lake (Bhojtal)", "Lake", "Bhopal", "Madhya Pradesh"),
    ("Lower Lake", "Lake", "Bhopal", "Madhya Pradesh"),
    ("Shahpura Lake", "Lake", "Bhopal", "Madhya Pradesh"),
    ("Keetham Lake", "Lake", "Agra", "Uttar Pradesh"),
    ("Ramgarh Taal", "Lake", "Gorakhpur", "Uttar Pradesh"),
    ("Moti Jheel", "Lake", "Kanpur", "Uttar Pradesh"),
    ("Radha Kund", "Lake", "Mathura", "Uttar Pradesh"),
    ("Kanwar Lake", "Lake", "Begusarai", "Bihar"),
    ("Motihari Lake", "Lake", "East Champaran", "Bihar"),
    ("Ghora Katora Lake", "Lake", "Rajgir", "Bihar"),
    ("Deepor Beel", "Lake", "Guwahati", "Assam"),
    ("Chandubi Lake", "Lake", "Kamrup", "Assam"),
    ("Son Beel", "Lake", "Karimganj", "Assam"),
    ("Haflong Lake", "Lake", "Dima Hasao", "Assam"),
    ("Rabindra Sarobar", "Lake", "Kolkata", "West Bengal"),
    ("Mirik Lake", "Lake", "Darjeeling", "West Bengal"),
    ("Senchal Lake", "Lake", "Darjeeling", "West Bengal"),
    ("Subhash Sarobar", "Lake", "Kolkata", "West Bengal"),
    ("Chilika Lake", "Lake", "Puri", "Odisha"),
    ("Ansupa Lake", "Lake", "Cuttack", "Odisha"),
    ("Kanjia Lake", "Lake", "Bhubaneswar", "Odisha"),
    ("Lonar Lake", "Lake", "Buldhana", "Maharashtra"),
    ("Powai Lake", "Lake", "Mumbai", "Maharashtra"),
    ("Rankala Lake", "Lake", "Kolhapur", "Maharashtra"),
    ("Ambazari Lake", "Lake", "Nagpur", "Maharashtra"),
    ("Salim Ali Lake", "Lake", "Aurangabad", "Maharashtra"),
    ("Hussain Sagar", "Lake", "Hyderabad", "Telangana"),
    ("Osman Sagar", "Lake", "Hyderabad", "Telangana"),
    ("Himayat Sagar", "Lake", "Hyderabad", "Telangana"),
    ("Pakhal Lake", "Lake", "Warangal", "Telangana"),
    ("Ramappa Lake", "Lake", "Mulugu", "Telangana"),
    ("Kolleru Lake", "Lake", "Eluru", "Andhra Pradesh"),
    ("Pulicat Lake", "Lake", "Nellore", "Andhra Pradesh"),
    ("Kondakarla Ava", "Lake", "Visakhapatnam", "Andhra Pradesh"),
    ("Ulsoor Lake", "Lake", "Bengaluru", "Karnataka"),
    ("Hebbal Lake", "Lake", "Bengaluru", "Karnataka"),
    ("Kukkarahalli Lake", "Lake", "Mysuru", "Karnataka"),
    ("Karanji Lake", "Lake", "Mysuru", "Karnataka"),
    ("Agara Lake", "Lake", "Bengaluru", "Karnataka"),
    ("Sankey Tank", "Lake", "Bengaluru", "Karnataka"),
    ("Ooty Lake", "Lake", "Ooty", "Tamil Nadu"),
    ("Kodaikanal Lake", "Lake", "Kodaikanal", "Tamil Nadu"),
    ("Chembarambakkam Lake", "Lake", "Chennai", "Tamil Nadu"),
    ("Veeranam Lake", "Lake", "Cuddalore", "Tamil Nadu"),
    ("Red Hills Lake", "Lake", "Chennai", "Tamil Nadu"),
    ("Vembanad Lake", "Lake", "Kochi", "Kerala"),
    ("Ashtamudi Lake", "Lake", "Kollam", "Kerala"),
    ("Sasthamcotta Lake", "Lake", "Kollam", "Kerala"),
    ("Pookode Lake", "Lake", "Wayanad", "Kerala"),
    ("Sanjay Lake", "Lake", "Delhi", "Delhi"),
    ("Bhalswa Lake", "Lake", "Delhi", "Delhi"),
    ("Hauz Khas Lake", "Lake", "Delhi", "Delhi"),
    ("Badkhal Lake", "Lake", "Faridabad", "Haryana"),
    ("Karna Lake", "Lake", "Karnal", "Haryana"),
    ("Blue Bird Lake", "Lake", "Hisar", "Haryana"),
    ("Damdama Lake", "Lake", "Gurugram", "Haryana"),
    ("Harike Lake", "Lake", "Tarn Taran", "Punjab"),
    ("Kanjli Wetland", "Lake", "Kapurthala", "Punjab"),
    ("Ropar Lake", "Lake", "Rupnagar", "Punjab"),
    ("Dimna Lake", "Lake", "Jamshedpur", "Jharkhand"),
    ("Ranchi Lake", "Lake", "Ranchi", "Jharkhand"),
    ("Topchanchi Lake", "Lake", "Dhanbad", "Jharkhand"),
    ("Dalpat Sagar Lake", "Lake", "Jagdalpur", "Chhattisgarh"),
    ("Budha Talab", "Lake", "Raipur", "Chhattisgarh"),
    ("Kallada Lake", "Lake", "Kollam", "Kerala"),
    ("Bellandur Lake", "Lake", "Bengaluru", "Karnataka"),
    ("Varthur Lake", "Lake", "Bengaluru", "Karnataka"),
    ("Madiwala Lake", "Lake", "Bengaluru", "Karnataka"),
    ("Lakeside Lake", "Lake", "Ooty", "Tamil Nadu"),
    ("Singanallur Lake", "Lake", "Coimbatore", "Tamil Nadu"),
    ("Valankulam Lake", "Lake", "Coimbatore", "Tamil Nadu"),
    ("Kurichi Lake", "Lake", "Coimbatore", "Tamil Nadu"),
    ("Yercaud Lake", "Lake", "Yercaud", "Tamil Nadu"),
    ("Udhagamandalam Lake", "Lake", "Ooty", "Tamil Nadu"),
    ("Pechiparai Reservoir", "Lake", "Kanyakumari", "Tamil Nadu"),
    ("Mettur Dam Lake", "Lake", "Salem", "Tamil Nadu"),
    ("Bhavanisagar Reservoir", "Lake", "Erode", "Tamil Nadu"),
    ("Sathanur Reservoir", "Lake", "Tiruvannamalai", "Tamil Nadu"),
    ("Sholayar Reservoir", "Lake", "Valparai", "Tamil Nadu"),
    ("Aaliyar Reservoir", "Lake", "Pollachi", "Tamil Nadu"),
    ("Pamban Lake", "Lake", "Rameswaram", "Tamil Nadu"),
    ("Manimuthar Reservoir", "Lake", "Tirunelveli", "Tamil Nadu"),
    ("Papanasam Lake", "Lake", "Tirunelveli", "Tamil Nadu"),
    ("Karamana River Reservoir", "Lake", "Thiruvananthapuram", "Kerala"),
    ("Neyyar Reservoir", "Lake", "Thiruvananthapuram", "Kerala"),
    ("Aruvikkara Reservoir", "Lake", "Thiruvananthapuram", "Kerala"),
    ("Peppara Reservoir", "Lake", "Thiruvananthapuram", "Kerala"),
    ("Thenmala Reservoir", "Lake", "Kollam", "Kerala"),
    ("Idukki Reservoir", "Lake", "Idukki", "Kerala"),
    ("Mullaperiyar Lake", "Lake", "Idukki", "Kerala"),
    ("Ponmudi Reservoir", "Lake", "Idukki", "Kerala"),
    ("Anayirankal Reservoir", "Lake", "Idukki", "Kerala"),
    ("Mattupetty Reservoir", "Lake", "Munnar", "Kerala"),
    ("Kundala Lake", "Lake", "Munnar", "Kerala")
]

# Shuffle to mix rivers and lakes
random.seed(42)
random.shuffle(water_bodies)

# Take exactly 280 monitoring locations to hit ~7280 rows with 26 years
selected_water_bodies = water_bodies[:280]

# Verify counts
rivers_count = sum(1 for wb in selected_water_bodies if wb[1] == "River")
lakes_count = sum(1 for wb in selected_water_bodies if wb[1] == "Lake")
print(f"Total Selected locations: {len(selected_water_bodies)}")
print(f"Rivers: {rivers_count}, Lakes: {lakes_count}")

# Coordinate bounding boxes for states to generate realistic Lat/Lon
state_bounds = {
    "Delhi": (28.5, 28.7, 77.1, 77.3),
    "Jammu & Kashmir": (32.7, 34.5, 74.0, 76.5),
    "Himachal Pradesh": (31.0, 32.5, 76.0, 78.0),
    "Uttarakhand": (29.5, 31.0, 78.0, 80.0),
    "Punjab": (30.0, 32.0, 74.0, 76.5),
    "Haryana": (28.0, 30.0, 75.0, 77.5),
    "Rajasthan": (24.5, 28.5, 70.0, 76.5),
    "Uttar Pradesh": (25.0, 28.5, 77.5, 84.0),
    "Bihar": (25.0, 27.5, 83.5, 88.0),
    "West Bengal": (21.5, 27.0, 86.0, 89.5),
    "Assam": (25.0, 28.0, 90.0, 95.5),
    "Jharkhand": (22.0, 24.5, 83.5, 87.5),
    "Odisha": (18.0, 22.0, 81.5, 87.0),
    "Chhattisgarh": (18.0, 24.0, 80.0, 84.5),
    "Madhya Pradesh": (21.5, 26.5, 74.0, 82.5),
    "Gujarat": (21.0, 24.0, 69.0, 74.0),
    "Maharashtra": (16.0, 21.0, 72.5, 80.0),
    "Telangana": (16.0, 19.5, 77.5, 81.0),
    "Andhra Pradesh": (13.5, 19.0, 79.0, 84.5),
    "Karnataka": (12.0, 18.0, 74.0, 78.5),
    "Goa": (15.0, 15.8, 73.7, 74.2),
    "Kerala": (8.5, 12.5, 75.5, 77.5),
    "Tamil Nadu": (8.5, 13.5, 77.0, 80.0)
}

# Pollution categorization for states/cities
polluted_cities = {"Delhi", "Kanpur", "Mumbai", "Kolkata", "Chennai", "Hyderabad", "Bengaluru", "Ahmedabad", "Surat", "Vapi"}
pristine_states = {"Uttarakhand", "Himachal Pradesh", "Jammu & Kashmir"}

rows = []
station_id = 1

for wb_name, wb_type, city, state in selected_water_bodies:
    # 1. Determine base profile category
    if city in polluted_cities or state == "Delhi":
        profile = "polluted"
    elif state in pristine_states:
        profile = "pristine"
    else:
        profile = "moderate"
        
    # Generate coordinates
    bounds = state_bounds.get(state, (20.0, 24.0, 75.0, 80.0))
    lat = round(random.uniform(bounds[0], bounds[1]), 4)
    lon = round(random.uniform(bounds[2], bounds[3]), 4)
    
    # 2. Determine pollutant base values and trends
    # O2 (Dissolved Oxygen): Higher is better
    # NO3 (Nitrate), NO2 (Nitrite), SO4 (Sulfate), PO4 (Phosphate), CL (Chloride): Lower is better
    if profile == "pristine":
        o2_base, o2_trend, o2_noise = 11.0, -0.015, 0.3
        no3_base, no3_trend, no3_noise = 0.4, 0.008, 0.05
        no2_base, no2_trend, no2_noise = 0.008, 0.0001, 0.002
        so4_base, so4_trend, so4_noise = 12.0, 0.08, 1.2
        po4_base, po4_trend, po4_noise = 0.04, 0.0008, 0.008
        cl_base, cl_trend, cl_noise = 10.0, 0.05, 0.8
    elif profile == "polluted":
        o2_base, o2_trend, o2_noise = 4.2, -0.07, 0.5
        no3_base, no3_trend, no3_noise = 12.5, 0.22, 1.5
        no2_base, no2_trend, no2_noise = 0.38, 0.009, 0.04
        so4_base, so4_trend, so4_noise = 175.0, 2.8, 15.0
        po4_base, po4_trend, po4_noise = 1.45, 0.035, 0.12
        cl_base, cl_trend, cl_noise = 340.0, 4.5, 22.0
    else: # moderate
        o2_base, o2_trend, o2_noise = 7.8, -0.035, 0.4
        no3_base, no3_trend, no3_noise = 3.2, 0.07, 0.4
        no2_base, no2_trend, no2_noise = 0.07, 0.0018, 0.008
        so4_base, so4_trend, so4_noise = 55.0, 0.75, 4.5
        po4_base, po4_trend, po4_noise = 0.28, 0.005, 0.025
        cl_base, cl_trend, cl_noise = 60.0, 0.85, 4.8

    # Apply type specific multiplier (lakes have lower oxygen and higher nutrients due to eutrophication/standing water)
    if wb_type == "Lake":
        o2_base *= 0.88
        po4_base *= 1.25
        no3_base *= 1.15
        
    # Unique multiplier for each station to introduce geographical signature
    station_mults = {
        'O2': random.uniform(0.9, 1.1),
        'NO3': random.uniform(0.8, 1.2),
        'NO2': random.uniform(0.8, 1.2),
        'SO4': random.uniform(0.8, 1.2),
        'PO4': random.uniform(0.8, 1.2),
        'CL': random.uniform(0.8, 1.2)
    }

    # Generate records from 2000 to 2025
    for year in range(2000, 2026):
        t = year - 2000
        
        # Calculate trended values with station-specific multiplier and add yearly noise
        o2 = (o2_base + o2_trend * t) * station_mults['O2'] + np.random.normal(0, o2_noise)
        no3 = (no3_base + no3_trend * t) * station_mults['NO3'] + np.random.normal(0, no3_noise)
        no2 = (no2_base + no2_trend * t) * station_mults['NO2'] + np.random.normal(0, no2_noise)
        so4 = (so4_base + so4_trend * t) * station_mults['SO4'] + np.random.normal(0, so4_noise)
        po4 = (po4_base + po4_trend * t) * station_mults['PO4'] + np.random.normal(0, po4_noise)
        cl = (cl_base + cl_trend * t) * station_mults['CL'] + np.random.normal(0, cl_noise)
        
        # Bounds checks to keep values physical
        o2 = max(0.2, min(o2, 15.0))
        no3 = max(0.01, no3)
        no2 = max(0.001, no2)
        so4 = max(0.1, so4)
        po4 = max(0.005, po4)
        cl = max(0.5, cl)
        
        # Round values for cleanliness
        o2 = round(o2, 2)
        no3 = round(no3, 2)
        no2 = round(no2, 3)
        so4 = round(so4, 2)
        po4 = round(po4, 3)
        cl = round(cl, 2)
        
        rows.append({
            "Station_ID": station_id,
            "Water Body Name": wb_name,
            "Water Body Type": wb_type,
            "State": state,
            "City/District": city,
            "Latitude": lat,
            "Longitude": lon,
            "Year": year,
            "O2": o2,
            "NO3": no3,
            "NO2": no2,
            "SO4": so4,
            "PO4": po4,
            "CL": cl
        })
        
    station_id += 1

# Create DataFrame
df = pd.DataFrame(rows)
print(f"Generated DataFrame shape: {df.shape}")

# Write to file
df.to_csv("PB_All_2000_2021_named.csv", sep=";", index=False)
print("Expanded dataset saved to PB_All_2000_2021_named.csv")
