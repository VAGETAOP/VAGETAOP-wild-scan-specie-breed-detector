"""
Breed information database
Contains details about animal breeds including diet, characteristics, and famous traits
"""

# Breed information database
BREED_INFORMATION = {
    # Horse breeds
    "Akhal-Teke": {
        "diet": "Hay, grass, grains, and supplements. Requires high-quality forage.",
        "famous_for": "Known for their metallic sheen coat, speed, and endurance. National horse of Turkmenistan.",
        "origin": "Turkmenistan",
        "temperament": "Intelligent, sensitive, and loyal"
    },
    "Appaloosa": {
        "diet": "Good quality hay, pasture grass, and grain supplements.",
        "famous_for": "Distinctive spotted coat pattern. Used by Native American Nez Perce tribe.",
        "origin": "United States",
        "temperament": "Gentle, intelligent, and willing"
    },
    "Arabian": {
        "diet": "High-quality hay, minimal grain. Prone to obesity if overfed.",
        "famous_for": "One of the oldest horse breeds. Known for distinctive head shape and high tail carriage.",
        "origin": "Middle East",
        "temperament": "Intelligent, spirited, and sensitive"
    },
    "Friesian": {
        "diet": "Good quality hay and controlled grain intake.",
        "famous_for": "Black coat, long flowing mane and tail. Used in dressage and driving.",
        "origin": "Netherlands",
        "temperament": "Gentle, willing, and intelligent"
    },
    "OrlovTrotter": {
        "diet": "Hay, oats, and mineral supplements.",
        "famous_for": "Fast trotting gait. Developed by Count Alexei Orlov.",
        "origin": "Russia",
        "temperament": "Energetic, good-natured, and hardworking"
    },
    "Percheron": {
        "diet": "Large amounts of hay and grain. Heavy feeder.",
        "famous_for": "Powerful draft horse. Often gray or black in color.",
        "origin": "France",
        "temperament": "Calm, intelligent, and willing"
    },
    "VladimirHeavyDraft": {
        "diet": "High-quality hay, oats, and specialized feed.",
        "famous_for": "Heavy draft work and agricultural use in Russia.",
        "origin": "Russia",
        "temperament": "Calm, strong, and hardworking"
    },
    
    # Hen breeds
    "Australorp": {
        "diet": "Layer feed, kitchen scraps, and free-range insects.",
        "famous_for": "Excellent egg layers (record: 364 eggs in 365 days). Developed in Australia.",
        "origin": "Australia",
        "temperament": "Calm, docile, and good foragers"
    },
    "Black Star Chicken": {
        "diet": "Commercial layer feed, grains, and greens.",
        "famous_for": "Hybrid breed known for high egg production and black feathers.",
        "origin": "United States",
        "temperament": "Hardy, adaptable, and productive"
    },
    "Blue Plymouthrock": {
        "diet": "Balanced chicken feed, kitchen scraps, and insects.",
        "famous_for": "Dual-purpose breed (meat and eggs). Blue-gray plumage.",
        "origin": "United States",
        "temperament": "Calm, friendly, and motherly"
    },
    "Brahma": {
        "diet": "Standard chicken feed with adequate protein.",
        "famous_for": "Known as 'King of Chickens'. Feathery legs and large size.",
        "origin": "United States (from Asian stock)",
        "temperament": "Calm, docile, and cold-hardy"
    },
    "Golden Comet": {
        "diet": "Layer feed, grains, and supplemental calcium.",
        "famous_for": "Hybrid sex-link chicken. Excellent egg production.",
        "origin": "United States",
        "temperament": "Friendly, active, and productive layers"
    },
    "Leghorn": {
        "diet": "High-quality layer feed with calcium supplements.",
        "famous_for": "Prolific white egg layers. Famous cartoon character 'Foghorn Leghorn'.",
        "origin": "Italy",
        "temperament": "Active, noisy, and excellent foragers"
    },
    "Lohmann": {
        "diet": "Commercial layer feed optimized for egg production.",
        "famous_for": "Commercial hybrid breed. Exceptional egg-laying performance.",
        "origin": "Germany",
        "temperament": "Adaptable, efficient, and productive"
    },
    "PlymouthRock": {
        "diet": "Balanced feed, kitchen scraps, and free-range foraging.",
        "famous_for": "Dual-purpose breed. Barred feather pattern.",
        "origin": "United States",
        "temperament": "Calm, friendly, and good mothers"
    },
    "RIR": {
        "diet": "Layer feed, grains, and calcium supplements.",
        "famous_for": "Rhode Island Red - excellent brown egg layers. State bird of Rhode Island.",
        "origin": "United States",
        "temperament": "Hardy, active, and good foragers"
    },
    "Wyandotte": {
        "diet": "Standard chicken feed with occasional treats.",
        "famous_for": "Beautiful laced feather pattern. Cold-hardy and good layers.",
        "origin": "United States",
        "temperament": "Calm, docile, and good mothers"
    },
    
    # Cattle breeds
    "Alambadi": {
        "diet": "Grass, hay, and local vegetation. Well-adapted to sparse vegetation.",
        "famous_for": "Drought-resistant breed from Tamil Nadu. Used for draft and milk.",
        "origin": "India (Tamil Nadu)",
        "temperament": "Hardy, resilient, and adaptable"
    },
    "Amritmahal": {
        "diet": "Grass, hay, and straw. Efficient feed converters.",
        "famous_for": "Known as 'amrit' (nectar) mahal (precious). Former war horses of Mysore.",
        "origin": "India (Karnataka)",
        "temperament": "Courageous, loyal, and strong"
    },
    "Ayrshire": {
        "diet": "High-quality pasture, hay, and grain supplements.",
        "famous_for": "Excellent milk producers with high butterfat content.",
        "origin": "Scotland",
        "temperament": "Active, robust, and efficient grazers"
    },
    "Bargur": {
        "diet": "Forest grazing, grass, and agricultural byproducts.",
        "famous_for": "Dual-purpose breed from Western Ghats. Known for disease resistance.",
        "origin": "India (Tamil Nadu)",
        "temperament": "Hardy, adaptable, and strong"
    },
    "Bhadawari": {
        "diet": "Grass, crop residues, and local vegetation.",
        "famous_for": "High milk fat content (up to 8%). Adapted to harsh climates.",
        "origin": "India (Uttar Pradesh)",
        "temperament": "Resilient, efficient, and hardy"
    },
    "Dangi": {
        "diet": "Coarse grass, forest browse, and agricultural waste.",
        "famous_for": "Excellent draft animals. Well-suited for hilly terrain.",
        "origin": "India (Maharashtra)",
        "temperament": "Strong, hardy, and sure-footed"
    },
    "Deoni": {
        "diet": "Grass, hay, and concentrated feed.",
        "famous_for": "Dual-purpose breed. Good milk and draft capabilities.",
        "origin": "India (Maharashtra/Karnataka)",
        "temperament": "Calm, hardy, and versatile"
    },
    "Gir": {
        "diet": "Grass, hay, and agricultural byproducts.",
        "famous_for": "High milk yield with distinctive hump. Heat and disease resistant.",
        "origin": "India (Gujarat)",
        "temperament": "Gentle, intelligent, and heat-tolerant"
    },
    "Hallikar": {
        "diet": "Grass, hay, and minimal supplements.",
        "famous_for": "Fast and powerful draft animals. Former war horses.",
        "origin": "India (Karnataka)",
        "temperament": "Courageous, strong, and spirited"
    },
    "Hariana": {
        "diet": "Grass, wheat straw, and agricultural residues.",
        "famous_for": "Good draft animals and moderate milk producers.",
        "origin": "India (Haryana)",
        "temperament": "Hardy, adaptable, and strong"
    },
    "Jaffrabadi": {
        "diet": "Grass, hay, and coastal vegetation.",
        "famous_for": "Largest buffalo breed. High milk production.",
        "origin": "India (Gujarat)",
        "temperament": "Gentle, calm, and productive"
    },
    "Jersey": {
        "diet": "High-quality pasture, hay, and grain supplements.",
        "famous_for": "Highest butterfat milk. Small but efficient dairy cows.",
        "origin": "Jersey Channel Islands",
        "temperament": "Gentle, intelligent, and efficient"
    },
    "Kangayam": {
        "diet": "Coarse grass, hay, and crop residues.",
        "famous_for": "Excellent draft and riding animals. Disease resistant.",
        "origin": "India (Tamil Nadu)",
        "temperament": "Hardy, strong, and adaptable"
    },
    "Kankrej": {
        "diet": "Grass, hay, and desert vegetation.",
        "famous_for": "Dual-purpose breed. Heat and drought resistant.",
        "origin": "India (Gujarat/Rajasthan)",
        "temperament": "Hardy, adaptable, and strong"
    },
    "Kasargod": {
        "diet": "Grass, coconut leaves, and local vegetation.",
        "famous_for": "Dwarf cattle breed. Adapted to Kerala climate.",
        "origin": "India (Kerala)",
        "temperament": "Hardy, adaptable, and low-maintenance"
    },
    "Kenkatha": {
        "diet": "Grass, hay, and agricultural byproducts.",
        "famous_for": "Draft animals. Good working ability in difficult terrain.",
        "origin": "India (Uttar Pradesh/Madhya Pradesh)",
        "temperament": "Strong, hardy, and reliable"
    },
    "Kherigarh": {
        "diet": "Grass, hay, and crop residues.",
        "famous_for": "Small but strong draft animals.",
        "origin": "India (Punjab)",
        "temperament": "Hardy, strong, and adaptable"
    },
    "Khillari": {
        "diet": "Grass, hay, and agricultural waste.",
        "famous_for": "Fast draft animals. Good for quick transport.",
        "origin": "India (Maharashtra)",
        "temperament": "Energetic, strong, and hardy"
    },
    "Krishna_Valley": {
        "diet": "Grass, hay, and river bank vegetation.",
        "famous_for": "Heavy draft animals. Well-suited for black soil.",
        "origin": "India (Karnataka)",
        "temperament": "Strong, calm, and hardy"
    },
    "Mehsana": {
        "diet": "Grass, hay, and concentrated feed.",
        "famous_for": "High milk-producing buffalo breed.",
        "origin": "India (Gujarat)",
        "temperament": "Calm, productive, and adaptable"
    },
    "Murrah": {
        "diet": "Green fodder, hay, and grain supplements.",
        "famous_for": "Highest milk yielding buffalo. 'Black gold' of India.",
        "origin": "India (Punjab/Haryana)",
        "temperament": "Calm, productive, and hardy"
    },
    "Nagori": {
        "diet": "Grass, hay, and desert vegetation.",
        "famous_for": "Excellent riding and draft animals. Fast runners.",
        "origin": "India (Rajasthan)",
        "temperament": "Hardy, fast, and adaptable"
    },
    "Nagpuri": {
        "diet": "Grass, hay, and agricultural byproducts.",
        "famous_for": "Dual-purpose breed. Good milk and draft capabilities.",
        "origin": "India (Maharashtra)",
        "temperament": "Hardy, adaptable, and versatile"
    },
    "Nili_Ravi": {
        "diet": "Green fodder, hay, and grain supplements.",
        "famous_for": "High milk yield with distinctive color markings.",
        "origin": "Pakistan (Punjab region)",
        "temperament": "Calm, productive, and hardy"
    },
    "Nimari": {
        "diet": "Grass, hay, and crop residues.",
        "famous_for": "Dual-purpose breed. Adapted to central India.",
        "origin": "India (Madhya Pradesh)",
        "temperament": "Hardy, adaptable, and strong"
    },
    "Ongole": {
        "diet": "Grass, hay, and agricultural byproducts.",
        "famous_for": "Large, muscular cattle. Heat and disease resistant.",
        "origin": "India (Andhra Pradesh)",
        "temperament": "Hardy, strong, and adaptable"
    },
    "Pulikulam": {
        "diet": "Grass, hay, and forest vegetation.",
        "famous_for": "Hardy draft animals. Used in traditional bull fights.",
        "origin": "India (Tamil Nadu)",
        "temperament": "Strong, courageous, and hardy"
    },
    "Rathi": {
        "diet": "Grass, hay, and concentrated feed.",
        "famous_for": "Dual-purpose breed. Good milk and meat production.",
        "origin": "India (Rajasthan)",
        "temperament": "Hardy, adaptable, and productive"
    },
    "Red_Dane": {
        "diet": "High-quality pasture, hay, and grain supplements.",
        "famous_for": "Red-colored dual-purpose cattle. Good milk and meat.",
        "origin": "Denmark",
        "temperament": "Calm, efficient, and productive"
    },
    "Red_Sindhi": {
        "diet": "Grass, hay, and drought-resistant vegetation.",
        "famous_for": "Heat and drought resistant. Good milk producers.",
        "origin": "Pakistan (Sindh)",
        "temperament": "Hardy, adaptable, and productive"
    },
    "Sahiwal": {
        "diet": "Grass, hay, and agricultural byproducts.",
        "famous_for": "High milk yield with heat tolerance. Disease resistant.",
        "origin": "Pakistan (Punjab)",
        "temperament": "Gentle, hardy, and productive"
    },
    "Surti": {
        "diet": "Grass, hay, and intensive feed.",
        "famous_for": "Small but efficient dairy buffalo. High butterfat.",
        "origin": "India (Gujarat)",
        "temperament": "Calm, adaptable, and productive"
    },
    "Tharparkar": {
        "diet": "Grass, hay, and desert vegetation.",
        "famous_for": "Heat and drought resistant. Good milk producers.",
        "origin": "India/Pakistan (Thar Desert)",
        "temperament": "Hardy, adaptable, and efficient"
    },
    "Umblachery": {
        "diet": "Grass, hay, and crop residues.",
        "famous_for": "Draft animals. Well-suited for Tamil Nadu climate.",
        "origin": "India (Tamil Nadu)",
        "temperament": "Hardy, strong, and adaptable"
    },
    "Vechur": {
        "diet": "Grass, hay, and kitchen waste.",
        "famous_for": "Smallest cattle breed in the world. High-fat milk.",
        "origin": "India (Kerala)",
        "temperament": "Hardy, adaptable, and efficient"
    }
}

def get_breed_info(species: str, breed: str) -> dict:
    """
    Get breed information including diet and famous traits
    
    Args:
        species: Animal species (horse, hen, cattle)
        breed: Breed name
    
    Returns:
        Dictionary with breed information or empty dict if not found
    """
    return BREED_INFORMATION.get(breed, {})
