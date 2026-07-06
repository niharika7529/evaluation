from turtle import color

from fastapi.params import Body


reference_data = {
    "washing Machine": {
        "function type": ["semi automatic", "fully automatic" , "Manual Washer"],
        "capacity": ["6kg", "7kg", "8kg", "9kg", "10kg"],
        "Load type": ["top load", "front load","front Load", "Portable"],
        "built-in heater": ["yes", "no" ,"steam Wash"],
        "body Material": ["plastic"," ABS plastic" ,"metal", "stainless steel"],
    },

    "ceiling fan": {
        "blade size": ["1200 mm" , "900mm","1400 mm", "1600 mm"],
        "power": ["75W", "100W", "120W"],
        " motor type":["BLDC motor","copper winding motor","Aluminium winding motor"],
        "power consumption": [ "28w","32w","75W", "100W", "120W" , "other"],
        "Speed": ["350 RPM", "400 RPM", "390 RPM", "850 RPM(for 600mm)"],
        "Air Delivery (CMM)": ["210  m³/min", "220  m³/min", "230  m³/min", "240  m³/min"],
        "Numner of Blades": ["3", "4", "5"],
        "remote control": ["yes", "no"],
         },

    "Laptop": {
        "ram": ["4GB", "8GB", "16GB", "32GB"],
        "storage type": ["HDD", "SSD", "HDD+SSD", "eMMC", "other"],
        "storage capacity": ["256GB", "512GB", "1TB", "2TB", "4TB"],
        "processor": [" intel core i3", "intel core i5", "intel core i7", "AMD Ryzen 5", "AMD Ryzen 7" ,"intel platinum" , "intel celeron " , "Apple M series", "other"],
        "graphics card": ["integrated","NVIDIA 2GB", "NVIDIA 4GB", "NVIDIA 6GB", "NVIDIA 8GB", "AMD Radeon 2GB", "AMD Radeon 4GB", "other"],
        "operating system": ["Windows 10", "Windows 11", "Linux", "MacOS","DOS","chrome OS","No OS" ,"other"],
        "usage": ["gaming", "office work", "video editing", "programming", "graphic design", "other"],
        "touchscreen": ["yes", "no"],
    },

    "Office chair": {
     "base material": ["Nylon","chrome","Aluminum","MS","PP(polypropylene)", "other"],
     "upholstery material": ["Fabric","PU leather","Mesh","PVC leather","Leatherette","Microfiber","other"],
     "chair type": ["Task chair","Executive chair","Ergonomic chair","Mesh chair ","Recliner chair","workstation chair","Visitor chair", "Revolving chair","Other"],
     "color": ["Black","Gray","Blue","Red","Brown","White","Green","Yellow"],
     "back type": ["High back","Mid back","Low back","Other"],
     "mechanism type": ["Tilt","Synchro-tilt","single Lock tilt","Center-tilt", "multi-functional","Other"],
     "Armrest type": ["Fixed","Adjustable","padded","2D Adjustable","3D Adjustable","Without Armrest"],
     "headrest type": ["Fixed","Adjustable","without headrest"],
     
    },

    "Air cooler": {
        "Tank capacity": ["20 L", "40L", "70 L", "80 L", "90 L", "100 L", "120 L"],
        "cooler type": ["desert", "personal", "industrial", "tower", "window", "commercial"],
        "Body Material": ["plastic", "metal"],
        "model":["standard series ","premium series","eco series","pro series" ,"deluxe series","compact series", "smart series","heavy duty series","jumbo series","classic series"],
         "Cooling media": ["honeycomb", "wood wool"],
         "Air Delivery ": ["3500 CMH", "4000 CMH", "4500 CMH", "5000 CMH", "5500 CMH", "10000 CMH"],
         "cooling area": ["100 sq.ft", "200 sq.ft", "300 sq.ft", "400 sq.ft", "500 sq.ft", "600 sq.ft", "700 sq.ft", "800 sq.ft", "900 sq.ft", "1000 sq.ft"],
        "control type": ["manual", "remote control", "smart control"],
        "inverter compatible": ["yes", "no"],
    },

    "LED Tv": {
        "screen size": [ "24 inch", "32 inch", "40 inch", "43 inch", "50 inch", "55 inch", "65 inch", "75 inch"],
        "screeen resolution": ["HD", "Full HD", "4K UHD", "8K UHD" , "SD"],
        "smart tv ": ["yes", "no"],\
        "screen shape": ["flat", "curved"],
        "refresh rate": ["60Hz", "75Hz", "100Hz", "120Hz", "144Hz"],
        "operating system": ["Android", "google" ,"Tizen", "webOS", "Roku", "Fire TV", "linux","proprietary OS"],
        "HDMI ports": ["1", "2", "3", "4", "5"],
        "USB ports": ["1", "2", "3", "4", "5"],
    
    },

    "refrigerator": {
        "number of doors": ["1", "2", "3", "4"],
        "product type": ["chiller", "freezer", "chiller cum freezer"],
        "length": ["4ft", "5ft", "6ft", "3ft", "2ft"],
        "capacity": ["100L", "170L", "200L", "300L", "400L", "500L", "600L"],
        "body material": ["stainless steel", "SS 304", "SS 202"],
        "counter ype": ["worktop", "Make Line"],
        "compressor placement": ["right side", "left side"],
        "Defrost type": ["Auto Defrost", "Manual Defrost"]

    },

    "Microwave Oven": {
        "capacity": ["20L", "25L", "30L", "35L", "34L","17L"],
        "microwave type": ["solo", "grill", "convection" , "Convention Grill"],
        "power consumption": ["800W", "1000W", "1100W", "700w"],
        "control type": ["Mechanical knob","Tact Button" , "touch keypad","jog Dial"],
        "cavity material": ["stainless steel", "ceramic enamel", "aluminum" , "painted steel"],
        "door type": ["side opening", "drop down"],
        "Auto cook menu": ["no auto cook menu", "10 menu"," 50 menu" ," 100 menu","200 menu"],
        "turnable size": ["245mm", "270mm", "300mm", "315mm"],
                     
    },

    "power bank": {
        "capacity": ["2000mAh", "4000mAh", "5000mAh", "8000mAh", "10000mAh", "20000mAh", "30000mAh"],
        "max oupt power": ["5W", "10W", "15W", "18W", "20W", "30W", "45W", "60W"],
        "output ports": ["1", "2", "3", "4"],
        "battery type": ["Li-ion", "Li-polymer"],
        "input connector": ["Micro USB", "Type-C","Micro USB; Type C" "Lightning" , "Lightning" ,"Dc pin" ],
        "output connector": ["USB-A", "USB A ; type C","Type C", "USB A ; Micro USB"],
        "fast charging ":["no" ,"Quick Charge 3.0", "power Delivery" , "QC+PD" , "proprietary Fast"],
        "wireless charging": [ "no" , "Qi wireless " ,"MG safe"],
        "Body Material": ["ABS plastic", "Aluminum", "Metal","PC +ABS","Rubber Coated"]
    },

    "electric kettle": {
        "capacity": ["0.5L", "0.8L", "1.0L", "1.5L", "20L"],
        "power": ["1000W", "1500W", "1350W", "2000W", "2200W" , "600W"],
        "body material": ["stainless steel", "Silicone", "Glass", "Plastic"],
        "type": ["standard","Foldabale","Multi-cook","kettle With Tray"],
        "Heating Element material": ["stainless steel", "SS 304", "SS 202"],
        "custom Branding": ["yes", "no"],
        "features": ["auto shut-off", "boil-dry protection", " 360-degree cordless Base", "concealed Element","Indicator Light","wide Mouth","Cord Winder"],
    },

    "sewing machine": {
      "operation type": ["manual", "electric", "computerized" ,"Automatic"],
      "stitch functions":["1", "7","9","14","21","30","50", "70" ,"100"],
      "with Motor":["No" , "external Motor","built-in Motor"],
      "Max Sewing speed":["500 SPM", "550 SPM", "600 SPM", "700 SPM", "800 SPM"],
      "Buttonhole Type":["4 step", "1 step", "no buttonhole" ],
      "intended Use Environment":["Home use","tailor shop","industrial use","boutique use" ,"training Center use"],
      "Body Material":["Plastic","Metal","Aluminium"],
      "free ARm":["yes", "no"],
      "LED Light":["yes", "no"],
    },

    "water Tank":{
        "capacity": ["200L", "500L", "1000L", "1500L", "2000L", "3000L", "4000L", "5000L" ,"10000L"],
        "Tank type": ["underground", "overhead", "ground level" ,"Loft"],
        "Materaial": [ "stainless steel", "HDPE","LLDPE","LDPE","FRP","PVC","Mild Steel","Concrete"],
        "Layers": ["single layer", "2 layer", "3 layer", "4 layer", "5 layer"],
        "Application": ["domestic", "industrial", "agricultural", "commercial" , "institutional"],
        "Manhole diameter": ["380mm", "400mm", "500mm", "550mm", "700mm", "800mm"],
        "intel size": ["0.75 inch","1 inch", "1.5 inch", "2 inch", "2.5 inch", "3 inch", "4 inch"],
        "outlet size": ["0.75 inch","1 inch", "1.5 inch", "2 inch", "2.5 inch", "3 inch", "4 inch"],

    }
    


}
