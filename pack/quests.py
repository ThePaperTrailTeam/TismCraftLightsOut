"""The questline of TC's Lights Out, for Odyssey Quests (Heracles).

quest_files() returns the files that go in overrides/config/heracles/.
Each quest is a JSON file in quests/<chapter>/<id>.json. groups.txt sets
the order of the chapters.

A quest is (id, title, icon, x, y, dependencies, tasks, rewards, text).
x and y are grid cells. The script multiplies them by STEP.

The story: the night is a curse, and Kenny is the curse in a body. His
hunt stops only when the Ender Dragon dies. Each chapter takes the player
one step nearer to the End, and the other stalkers wear down the mind on
the way.
"""
import json

STEP = 36

# Heracles 2.0.3 does not center a chapter when it opens. It sets the view
# offset to half the width of the chapter plus a margin of 100, so the view
# centers on the point (-100, -100) to the left of and above the right and
# bottom edges. quest_json() moves each chapter so that its last column and
# its last row are at -100 - HALF, which puts the center of the chapter in
# the center of the screen. HALF is half the width of a quest icon (24).
MARGIN = 100
HALF = 12


# Tasks -------------------------------------------------------------------

def item(name, amount=1, title=""):
    """Have `name` (an item ID or #tag) in the inventory."""
    task = {"type": "heracles:item", "item": name, "amount": amount,
            "collection": "AUTOMATIC"}
    if title:
        task["title"] = title
    return task


def kill(entity, amount=1):
    return {"type": "heracles:kill_entity", "entity": {"type": entity}, "amount": amount}


def enter(dimension):
    return {"type": "heracles:changed_dimension", "to": dimension}


def find(structure):
    """Stand in `structure` (an ID or #tag)."""
    return {"type": "heracles:structure", "structures": structure}


def visit(biome):
    return {"type": "heracles:biome", "biomes": biome}


def advancement(*names):
    """Get all the advancements in `names`."""
    return {"type": "heracles:advancement", "advancements": list(names)}


def check():
    """A box that the player clicks."""
    return {"type": "heracles:check"}


# Rewards -----------------------------------------------------------------

def give(name, count=1):
    return {"type": "heracles:item", "item": {"id": name, "count": count}}


def levels(amount):
    return {"type": "heracles:xp", "xptype": "LEVEL", "amount": amount}


# The quests --------------------------------------------------------------

FOG = "watching:main/"  # the advancements of From The Fog

CHAPTERS = {
    "Read Me": [
        ("r_start", "Lights Out", "minecraft:book", 0, 1, [], [check()],
         [give("minecraft:torch", 16)],
         ["# Welcome",
          "This chapter tells you the rules of the pack. Read a page, then click its box.",
          "Open this book with the button in your inventory. The other chapters are quests with rewards."]),
        ("r_keys", "Keys", "minecraft:lever", 0, 0, ["r_start"], [check()], [],
         ["# Keys of the pack",
          "- **U:** quest book",
          "- **C:** zoom",
          "- **B:** open the backpack that you wear. **Z:** change the tool in its hands",
          "- **K:** storage terminal",
          "- **V:** voice chat menu. **M:** mute your microphone. **N:** turn voice chat off",
          "- **G:** voice chat groups. **H:** hide the voice chat icons",
          "---",
          "Change keys in Options > Controls > Key Binds."]),
        ("r_night", "The Long Night", "minecraft:clock", 1, 0, ["r_start"], [check()], [],
         ["# The night",
          "A day lasts 2 minutes. A night lasts 40 minutes.",
          "- A bed sets your spawn point, but it does not skip the night.",
          "- Phantoms do not come.",
          "- Nights and caves are really dark. The moon phase changes how dark it is.",
          "- Sometimes the moon turns red or blue. Stay inside on a blood moon."]),
        ("r_mind", "Your Mind", "sanity_renewed:garland", 1, 1, ["r_start"], [check()], [],
         ["# Sanity",
          "The bar near your hunger bar is your sanity.",
          "- The dark, rain, damage, hunger and monsters near you lower it.",
          "- Food, pets, campfires, good music, carpets, paths and fishing raise it.",
          "When it is low, you hear and see things that are not there.",
          "When it is empty, the things become real. The Keep Your Mind chapter shows how to stay sane."]),
        ("r_dark", "The Dark Bites", "minecraft:lantern", 1, 2, ["r_start"], [check()], [],
         ["# Murk",
          "Do not stay in full darkness. After some seconds a warning shows.",
          "If you stay, the dark makes you blind and hurts you.",
          "A torch or a lantern in your hand counts as light. So does the light of a friend near you."]),
        ("r_death", "When You Die", "minecraft:skeleton_skull", 2, 0, ["r_night"], [check()], [],
         ["# Graves",
          "When you die, your items and your experience go into a grave.",
          "- You get a death compass. It points to your grave.",
          "- For 15 minutes, only you can open the grave. After that, all players can."]),
        ("r_loot", "Loot Chests", "minecraft:chest", 2, 1, ["r_mind"], [check()], [],
         ["# Lootr",
          "Loot chests in structures are gold. A chest that you opened turns blue.",
          "All players share one inventory in each loot chest. Take what you need and leave the rest for your friends."]),
        ("r_voice", "Voice Chat", "minecraft:note_block", 2, 2, ["r_dark"], [check()], [],
         ["# Simple Voice Chat",
          "Players near you hear you. Press **V** to open the voice chat menu.",
          "- Not every whisper that you hear comes from a friend.",
          "- If you hear a voice and see nobody, do not answer."]),
        ("r_sounds", "Listen", "minecraft:leather_boots", 1, 3, ["r_dark"], [check()], [],
         ["# Sound",
          "Sound is your best warning in this pack. Play with headphones.",
          "- Each player and each mob makes footsteps. If you hear steps and see nobody, stop and look around.",
          "- Each biome, cave and time of day has its own sound.",
          "- Sound echoes in caves, and walls make it quiet."]),
        ("r_radio", "Radios", "simpleradio:walkie_talkie", 2, 3, ["r_voice"], [check()], [],
         ["# Simple Radio",
          "Voice chat reaches only the players near you. A radio reaches far.",
          "- Two radios on the same frequency can talk to each other.",
          "- The chapter Static shows how to make them.",
          "If a radio speaks and no friend is on that frequency, turn it off."]),
        ("r_guests", "Uninvited", "minecraft:player_head", 3, 2, ["r_voice", "r_sounds"],
         [check()], [],
         ["# Who is online?",
          "After the third day, the server plays tricks on you.",
          "- Sometimes a player joins that nobody invited.",
          "- Signs appear where nobody put them.",
          "- Torches go out, or change.",
          "- You hear digging and steps when you are alone.",
          "Do not trust the chat. Ask your friends on voice chat."]),
        ("r_curse", "The Curse", "minecraft:wither_skeleton_skull", 4, 1,
         ["r_death", "r_loot", "r_guests", "r_radio"], [check()], [give("minecraft:bread", 8)],
         ["# What hunts you",
          "You are not alone in this world. Some things watch. Some things hunt.",
          "Only one thing breaks the curse: the death of the Ender Dragon.",
          "The chapter Kenny's Curse shows the way. Good luck."]),
    ],
    "The First Night": [
        ("logs", "Wood Before Dark", "minecraft:oak_log", 0, 1, [],
         [item("#minecraft:logs", 16)], [levels(1)],
         ["The day is short. Cut wood fast."]),
        ("torches", "Light", "minecraft:torch", 1, 0, ["logs"],
         [item("minecraft:torch", 32)], [give("minecraft:coal", 8)],
         ["Light is life here. Carry torches all the time."]),
        ("campfire", "A Fire to Sit By", "minecraft:campfire", 1, 1, ["logs"],
         [item("minecraft:campfire")], [levels(2)],
         ["A campfire near you slowly raises your sanity."]),
        ("door", "A Door That Locks", "minecraft:oak_door", 1, 2, ["logs"],
         [item("#minecraft:wooden_doors")], [levels(1)],
         ["Build a shelter with walls, a roof and a door. Light the inside."]),
        ("bed", "A Place to Wake", "minecraft:red_bed", 2, 2, ["door"],
         [item("#minecraft:beds")], [levels(2)],
         ["A bed does not skip the night here. It only sets the place where you wake after you die."]),
        ("iron", "Iron", "minecraft:iron_ingot", 2, 0, ["torches"],
         [item("minecraft:iron_ingot", 12)], [levels(3)],
         ["Mine in the light. Do not dig into a dark cave without a torch in your hand."]),
        ("lantern", "Lantern", "minecraft:lantern", 3, 0, ["iron"],
         [item("minecraft:lantern", 2)], [levels(2)],
         ["Hold a lantern in your off hand. It lights your way and keeps the dark away."]),
        ("food", "A Warm Meal", "minecraft:cooked_beef", 2, 1, ["campfire"],
         [item("#c:foods/cooked_meat", 8)], [levels(2)],
         ["Hunger lowers your sanity. Keep food with you."]),
        ("f_tools", "Stone Tools", "minecraft:stone_pickaxe", 1, 3, ["logs"],
         [item("minecraft:stone_pickaxe"), item("minecraft:stone_sword")], [levels(1)],
         ["Wood tools break fast. Stone is everywhere."]),
        ("f_furnace", "Furnace", "minecraft:furnace", 2, 3, ["f_tools"],
         [item("minecraft:furnace")], [give("minecraft:coal", 8)],
         ["Cook your food and smelt your ore."]),
        ("f_shield", "Shield", "minecraft:shield", 3, 2, ["iron"],
         [item("minecraft:shield")], [levels(2)],
         ["Some things here hit hard. Hold a shield and block."]),
        ("f_bucket", "Water", "minecraft:water_bucket", 3, 3, ["f_furnace"],
         [item("minecraft:water_bucket")], [levels(2)],
         ["Water puts out fire and breaks a long fall. Carry a bucket of it."]),
        ("f_armor", "Iron Armor", "minecraft:iron_chestplate", 4, 0, ["lantern"],
         [item("minecraft:iron_helmet"), item("minecraft:iron_chestplate"),
          item("minecraft:iron_leggings"), item("minecraft:iron_boots")], [levels(4)],
         ["Make a full set of iron armor."]),
        ("f_bow", "Bow", "minecraft:bow", 4, 2, ["f_shield"],
         [item("minecraft:bow"), item("minecraft:arrow", 32)], [levels(2)],
         ["Some things are better killed from far away."]),
        ("first_night", "The First Night", "minecraft:clock", 3, 1, ["lantern", "food", "bed"],
         [check()], [give("minecraft:golden_apple"), levels(3)],
         ["You have light, food and a door. Now wait for the night.",
          "Click the box when you are ready."]),
    ],
    "Keep Your Mind": [
        ("dog", "A Good Dog", "minecraft:bone", 0, 0, [],
         [advancement("minecraft:husbandry/tame_an_animal")], [levels(3)],
         ["Tame a wolf or a cat. A pet near you raises your sanity."]),
        ("music", "Good Music", "minecraft:jukebox", 0, 1, [],
         [item("minecraft:jukebox"), item("#c:music_discs")], [levels(3)],
         ["Good music raises your sanity. Some discs are not good music. Do not play disc 11."]),
        ("carpet", "Soft Floors", "minecraft:red_carpet", 0, 2, [],
         [item("#minecraft:wool_carpets", 16)], [levels(2)],
         ["Carpets and dirt paths raise your sanity when you walk on them."]),
        ("fish", "Quiet Water", "minecraft:fishing_rod", 1, 0, ["dog"],
         [advancement("minecraft:husbandry/fishy_business")], [levels(3)],
         ["Each fish that you catch raises your sanity."]),
        ("kitchen", "Home Cooking", "farmersdelight:cooking_pot", 1, 1, ["music"],
         [item("farmersdelight:cooking_pot")], [give("farmersdelight:rope", 8), levels(3)],
         ["Farmer's Delight meals keep you fed for a long time."]),
        ("bag", "Pack Your Bags", "travelersbackpack:standard", 1, 2, ["carpet"],
         [item("travelersbackpack:standard")], [levels(3)],
         ["A Travelers Backpack holds items, two tanks and tools. Wear it and press **B**."]),
        ("garland", "Garland", "sanity_renewed:garland", 2, 1, ["fish", "kitchen", "bag"],
         [item("sanity_renewed:garland")], [levels(5)],
         ["A garland slowly raises your sanity and makes you calmer. Look for its recipe in EMI."]),
        ("m_knife", "A Sharp Knife", "farmersdelight:flint_knife", 2, 0, ["kitchen"],
         [advancement("farmersdelight:main/craft_knife")], [levels(2)],
         ["Make a knife. It cuts food, and it cuts grass for straw."]),
        ("m_board", "Cutting Board", "farmersdelight:cutting_board", 3, 0, ["m_knife"],
         [advancement("farmersdelight:main/use_cutting_board")], [levels(3)],
         ["Put food on a cutting board and use your knife on it."]),
        ("m_soil", "Rich Soil", "farmersdelight:rich_soil", 2, 2, ["kitchen"],
         [advancement("farmersdelight:main/get_rich_soil")], [levels(3)],
         ["Organic compost turns into rich soil. Plants grow fast on it."]),
        ("m_rice", "Rice", "farmersdelight:rice", 3, 2, ["m_soil"],
         [advancement("farmersdelight:main/plant_rice")], [levels(2)],
         ["Plant rice in shallow water."]),
        ("m_feast", "A Feast", "farmersdelight:roast_chicken_block", 3, 1, ["garland", "m_board"],
         [advancement("farmersdelight:main/place_feast")], [levels(5)],
         ["Cook a feast and put it on the table. Eat it with your friends."]),
        ("m_nourish", "Nourishment", "farmersdelight:shepherds_pie", 4, 1, ["m_feast", "m_rice"],
         [advancement("farmersdelight:main/eat_nourishing_food")], [levels(5)],
         ["Eat a meal that gives Nourishment. While it lasts, you do not get hungry, and hunger does not take your sanity."]),
    ],
    "Hold the Fort": [
        ("h_chest", "Many Chests", "minecraft:chest", 0, 1, [],
         [item("minecraft:chest", 8)], [levels(2)],
         ["A long night is a long time inside. Make room for your things."]),
        ("h_connector", "Inventory Connector", "toms_storage:inventory_connector", 1, 1, ["h_chest"],
         [item("toms_storage:inventory_connector")], [levels(3)],
         ["Put it next to your chests. It joins all the chests that touch it or a cable."]),
        ("h_cable", "Cables", "toms_storage:inventory_cable", 2, 0, ["h_connector"],
         [item("toms_storage:inventory_cable", 16)], [levels(2)],
         ["Cables join chests that are far from the connector."]),
        ("h_terminal", "Storage Terminal", "toms_storage:storage_terminal", 2, 1, ["h_connector"],
         [item("toms_storage:storage_terminal")], [levels(3)],
         ["Put it on the connector. It shows the items in all the joined chests."]),
        ("h_crafting", "Crafting Terminal", "toms_storage:crafting_terminal", 3, 1, ["h_terminal"],
         [item("toms_storage:crafting_terminal")], [levels(4)],
         ["Craft with the items in your chests, from one screen."]),
        ("h_wireless", "Wireless Terminal", "toms_storage:wireless_terminal", 4, 1,
         ["h_crafting", "h_cable"],
         [item("toms_storage:wireless_terminal")], [levels(5)],
         ["Open your storage from a distance. Press **K** when it is in your inventory."]),
        ("h_iron_up", "Iron Backpack", "travelersbackpack:iron_tier_upgrade", 0, 3, [],
         [advancement("travelersbackpack:iron_upgrade")], [levels(3)],
         ["Put an iron upgrade on your backpack. It holds more."]),
        ("h_gold_up", "Gold Backpack", "travelersbackpack:gold_tier_upgrade", 1, 3, ["h_iron_up"],
         [advancement("travelersbackpack:gold_upgrade")], [levels(4)], []),
        ("h_dia_up", "Diamond Backpack", "travelersbackpack:diamond_tier_upgrade", 2, 3, ["h_gold_up"],
         [advancement("travelersbackpack:diamond_upgrade")], [levels(6)], []),
        ("h_neth_up", "Netherite Backpack", "travelersbackpack:netherite_tier_upgrade", 3, 3,
         ["h_dia_up"],
         [advancement("travelersbackpack:netherite_upgrade")], [levels(10)], []),
        ("h_loot10", "Treasure Hunter", "minecraft:chest", 0, 4, [],
         [advancement("lootr:10loot")], [levels(3)],
         ["Open 10 loot chests."]),
        ("h_loot50", "Grave Robber", "minecraft:barrel", 1, 4, ["h_loot10"],
         [advancement("lootr:50loot")], [levels(6)],
         ["Open 50 loot chests."]),
        ("h_loot100", "Nothing Left", "minecraft:ender_chest", 2, 4, ["h_loot50"],
         [advancement("lootr:100loot")], [give("minecraft:diamond", 4), levels(10)],
         ["Open 100 loot chests."]),
    ],
    "Static": [
        ("s_copper", "Copper", "minecraft:copper_ingot", 0, 1, [],
         [item("minecraft:copper_ingot", 16)], [levels(1)],
         ["Radios need copper. A lot of copper."]),
        ("s_wire", "Copper Wire", "simpleradio:copper_wire", 1, 1, ["s_copper"],
         [item("simpleradio:copper_wire", 8)], [levels(2)],
         ["Look for the recipes of Simple Radio in EMI."]),
        ("s_walkie", "Walkie-Talkie", "simpleradio:walkie_talkie", 2, 1, ["s_wire"],
         [item("simpleradio:walkie_talkie", 2)], [levels(3)],
         ["Make two. Give one to a friend, and set both to the same frequency.",
          "Now you can talk when you are far apart."]),
        ("s_transceiver", "Transceiver", "simpleradio:transceiver", 2, 2, ["s_wire"],
         [item("simpleradio:transceiver")], [levels(3)],
         ["A transceiver is a radio for your hand. Set its frequency to the frequency of your friends."]),
        ("s_smither", "Radiosmithing Station", "simpleradio:radiosmither", 2, 0, ["s_wire"],
         [item("simpleradio:radiosmither")], [levels(3)],
         ["At this station, you put modules into your radios."]),
        ("s_iron_module", "More Range", "simpleradio:iron_module", 3, 0, ["s_smither"],
         [item("simpleradio:iron_module")], [levels(4)],
         ["A range module makes a radio reach farther."]),
        ("s_diamond_module", "Much More Range", "simpleradio:diamond_module", 4, 0, ["s_iron_module"],
         [item("simpleradio:diamond_module")], [levels(8)], []),
        ("s_radio", "A Radio at Home", "simpleradio:radio", 3, 1, ["s_walkie", "s_transceiver"],
         [item("simpleradio:radio")], [levels(4)],
         ["A radio plays what it hears to all the players near it.",
          "Leave one at home on the frequency of your group. Then the people at home hear the people outside.",
          "Sometimes it plays other things."]),
        ("s_station", "A Radio Station", "simpleradio:antenna", 4, 1, ["s_radio"],
         [item("simpleradio:microphone"), item("simpleradio:transmitter"),
          item("simpleradio:receiver"), item("simpleradio:speaker"),
          item("simpleradio:antenna", 8)],
         [give("minecraft:golden_apple", 2), levels(8)],
         ["Build a station with a microphone, a transmitter, a receiver, a speaker and antennas.",
          "A tall antenna reaches farther."]),
    ],
    "The Wilds": [
        ("w_mountain", "High Ground", "minecraft:snow_block", 0, 1, [],
         [visit("#minecraft:is_mountain")], [levels(2)],
         ["There is no map. Climb a mountain and learn the land around your home."]),
        ("w_village", "Empty Houses", "minecraft:bell", 1, 0, ["w_mountain"],
         [find("#minecraft:village")], [give("minecraft:emerald", 4), levels(2)],
         ["Find a village. Villagers lock their doors at night, and the night is long."]),
        ("w_graveyard", "The Graveyard", "minecraft:cobblestone_wall", 1, 1, ["w_mountain"],
         [find("structory:graveyard")], [levels(3)],
         ["Find a graveyard. Do not dig."]),
        ("w_chapel", "The Old Chapel", "minecraft:candle", 1, 2, ["w_mountain"],
         [find("structory:abandoned_chapel")], [levels(3)],
         ["Find an abandoned chapel. Nobody prays here now."]),
        ("w_manor", "The Manor", "minecraft:dark_oak_door", 2, 0, ["w_village"],
         [find("structory:old_manor")], [levels(4)],
         ["Find an old manor. Count the rooms on the way in, and again on the way out."]),
        ("w_witch", "The Witch Hut", "minecraft:cauldron", 2, 1, ["w_graveyard"],
         [find("betterwitchhuts:witch_hut")], [levels(4)],
         ["Find a witch hut in the swamp."]),
        ("w_crypt", "The Crypt", "minecraft:chiseled_stone_bricks", 2, 2, ["w_chapel"],
         [find("nova_structures:creeping_crypt")], [levels(5)],
         ["Find a crypt. Bring more torches than you think you need."]),
        ("w_tower", "The Fire Tower", "minecraft:spruce_planks", 3, 0, ["w_manor"],
         [find("structory:firetower")], [levels(3)],
         ["Climb a fire tower and look out over the dark forest. Do you see a light? Do you see eyes?"]),
        ("w_temple", "Sand and Bones", "minecraft:chiseled_sandstone", 3, 1, ["w_witch"],
         [find("betterdeserttemples:desert_temple")], [levels(6)],
         ["Find a desert temple. Watch for traps."]),
        ("w_outpost", "Pillagers", "minecraft:crossbow", 3, 2, ["w_crypt"],
         [find("#minecraft:pillager_outpost")], [levels(5)], []),
        ("w_monument", "Under the Sea", "minecraft:prismarine", 4, 0, ["w_tower"],
         [find("betteroceanmonuments:ocean_monument")], [levels(8)],
         ["Find an ocean monument. The water is dark here too."]),
        ("w_trial", "Trial Chambers", "minecraft:trial_key", 4, 2, ["w_outpost"],
         [find("minecraft:trial_chambers")], [levels(8)], []),
        ("w_old_village", "The Old Village", "minecraft:cobblestone", 0, 2, ["w_mountain"],
         [find("serversidehorror:village_old_plains")], [levels(4)],
         ["Somewhere is a village from a very old version of the game. It should not be here. Nobody lives in it."]),
        ("w_pharaoh", "Eternal Slumber", "minecraft:sandstone", 4, 1, ["w_temple"],
         [advancement("betterdeserttemples:temple_clear")], [give("minecraft:golden_apple"), levels(8)],
         ["Kill the Pharaoh in the desert temple and end his curse. If only all curses ended so easily."]),
        ("w_tavern", "The Tavern", "minecraft:barrel", 1, 3, ["w_mountain"],
         [find("#nova_structures:taverns")], [levels(3)],
         ["Find a tavern. A warm light and a bed. Somebody left in a hurry."]),
        ("w_ruin_town", "A Dead Town", "minecraft:cracked_stone_bricks", 2, 3, ["w_tavern"],
         [find("#nova_structures:ruin_town")], [levels(4)],
         ["Find a town in ruins. Nobody lives here now. Somebody did."]),
        ("w_undead_crypt", "The Undead Crypt", "minecraft:zombie_head", 3, 3, ["w_ruin_town"],
         [find("#nova_structures:undead_crypt")], [levels(5)], []),
        ("w_citadel", "The Lone Citadel", "minecraft:stone_bricks", 4, 3, ["w_undead_crypt"],
         [find("#nova_structures:lone_citadel")], [levels(6)], []),
        ("w_villa", "The Witch Villa", "minecraft:brewing_stand", 1, 4, ["w_tavern"],
         [find("#nova_structures:witch_villa")], [levels(5)], []),
        ("w_illager_manor", "The Illager Manor", "minecraft:dark_oak_planks", 2, 4, ["w_villa"],
         [find("#nova_structures:illager_manor")], [levels(6)], []),
        ("w_lair", "The Toxic Lair", "minecraft:cobweb", 3, 4, ["w_illager_manor"],
         [advancement("nova_structures:adventure/kill_cave_spider_boss")],
         [give("minecraft:golden_apple"), levels(8)],
         ["Find the toxic lair and kill the Spider Queen."]),
        ("w_stray_fort", "The Stray Fort", "minecraft:packed_ice", 4, 4, ["w_lair"],
         [find("#nova_structures:stray_fort")], [levels(6)], []),
    ],
    "Something in the Fog": [
        ("fog_root", "From the Fog", "minecraft:white_stained_glass", 0, 2, [],
         [advancement(FOG + "root")], [levels(1)],
         ["# Something is out there",
          "You cannot see him. He can see you.",
          "These quests follow the signs that he leaves. You never fight him. You only learn to live with him."]),
        ("fog_three", "Is Someone Following Me?", "minecraft:clock", 1, 2, ["fog_root"],
         [advancement(FOG + "survive/3_days")], [levels(2)],
         ["Survive three days. Look behind you sometimes."]),
        ("fog_spot", "I Saw Someone", "minecraft:ender_eye", 2, 1, ["fog_three"],
         [advancement(FOG + "spotted_herobrine")], [levels(3)],
         ["A figure at the edge of the trees. White eyes. Then nothing."]),
        ("fog_tree", "I Did Not Cut That", "minecraft:oak_leaves", 2, 2, ["fog_three"],
         [advancement(FOG + "found_logless_tree")], [levels(3)],
         ["Find a tree with its trunk gone and its leaves still in the air."]),
        ("fog_tunnel", "A Tunnel Nobody Dug", "minecraft:stone_pickaxe", 2, 3, ["fog_three"],
         [advancement(FOG + "found_torch_tunnel")], [levels(3)],
         ["Find a tunnel that you did not dig. Do not go down it alone."]),
        ("fog_behind", "Behind You", "minecraft:carved_pumpkin", 3, 0, ["fog_spot"],
         [advancement(FOG + "jumpscared")], [levels(3)],
         ["Sooner or later, he is right behind you."]),
        ("fog_gift", "Who Left This?", "minecraft:chest", 3, 1, ["fog_spot"],
         [advancement(FOG + "dreadful_donation")], [levels(4)],
         ["Something left you a gift. Do you want it?"]),
        ("fog_grove", "Lava Did Not Do This", "minecraft:dead_bush", 3, 2, ["fog_tree"],
         [advancement(FOG + "found_leafless_grove")], [levels(4)],
         ["Find a grove where every leaf is gone."]),
        ("fog_place", "Built by Him", "minecraft:mossy_cobblestone", 3, 3, ["fog_tunnel"],
         [advancement(FOG + "found_herobrine_structure")], [levels(4)],
         ["Find a structure that he made."]),
        ("fog_miner", "What Was That?", "minecraft:iron_pickaxe", 3, 4, ["fog_tunnel"],
         [advancement(FOG + "ghost_miner")], [levels(4)],
         ["You hear digging near you in the mine. You are alone in the mine."]),
        ("fog_dog", "You Okay, Boy?", "minecraft:bone", 4, 0, ["fog_behind"],
         [advancement(FOG + "dog_growl")], [levels(4)],
         ["Your dog sees him before you do. Listen when it growls."]),
        ("fog_ten", "Ten Days", "minecraft:clock", 4, 2, ["fog_gift", "fog_grove", "fog_place"],
         [advancement(FOG + "survive/10_days")], [give("minecraft:golden_apple", 2), levels(5)],
         ["Survive ten days. He follows you all the way."]),
        ("fog_torch", "Mine Now", "minecraft:torch", 4, 4, ["fog_miner"],
         [advancement(FOG + "take_gm_torch")], [levels(5)],
         ["The ghost in the mine leaves a torch. Take it."]),
        ("fog_fifty", "Leave Me Alone", "minecraft:clock", 5, 2, ["fog_ten"],
         [advancement(FOG + "survive/50_days")], [give("minecraft:diamond", 4), levels(10)],
         ["Survive fifty days."]),
        ("fog_hundred", "I Have to Hide", "minecraft:clock", 6, 2, ["fog_fifty"],
         [advancement(FOG + "survive/100_days")], [give("minecraft:enchanted_golden_apple"), levels(20)],
         ["Survive one hundred days. He is still there."]),
        ("fog_shrine", "You Do Not Know What You Did", "minecraft:gold_block", 1, 1, ["fog_root"],
         [advancement(FOG + "built_shrine")], [levels(3)],
         ["Build a shrine to him, as in the old stories. Then wish that you had not."]),
        ("fog_nightmare", "Just a Bad Dream", "minecraft:white_bed", 1, 0, ["fog_shrine"],
         [advancement(FOG + "have_a_nightmare")], [levels(4)],
         ["Have a nightmare. It is only a dream. Right?"]),
        ("fog_unseen", "He Is Watching", "minecraft:spyglass", 4, 1, ["fog_spot"],
         [advancement(FOG + "didnt_notice_herobrine")], [levels(4)],
         ["He stood near you and watched, and you did not see him. The quest tells you that he was there."]),
        ("fog_named", "It Is Talking", "minecraft:name_tag", 4, 3, ["fog_gift"],
         [advancement(FOG + "named_dd_item")], [levels(5)],
         ["Find a gift from him with a name on it. Read the name."]),
        ("fog_200", "Get Me Out of Here", "minecraft:clock", 7, 2, ["fog_hundred"],
         [advancement(FOG + "survive/200_days")],
         [give("minecraft:enchanted_golden_apple", 2), levels(30)],
         ["Survive two hundred days."]),
    ],
    "The Hollow One": [
        ("hollow_1", "Stalker", "minecraft:skeleton_skull", 0, 0, [],
         [kill("hollowreborn:stalker")], [give("minecraft:iron_chestplate"), levels(5)],
         ["# Hollow Steve",
          "He watches. He learns. He follows.",
          "He moves when you look away, and he hears you when you sprint.",
          "Defeat him one time. Escape does not count."]),
        ("hollow_3", "Intruder", "minecraft:iron_sword", 1, 0, ["hollow_1"],
         [kill("hollowreborn:stalker", 3)], [give("minecraft:shield"), levels(5)],
         ["He searches your last position now. Defeat him three times."]),
        ("hollow_5", "Hunter", "minecraft:diamond", 2, 0, ["hollow_3"],
         [kill("hollowreborn:stalker", 5)], [give("minecraft:diamond", 4), levels(8)],
         ["He comes from the side now. Block his heavy strikes and hit back."]),
        ("hollow_7", "Predator", "minecraft:diamond_sword", 3, 0, ["hollow_5"],
         [kill("hollowreborn:stalker", 7)], [give("minecraft:golden_apple", 2), levels(8)],
         ["Seven times. He does not stop."]),
        ("hollow_10", "Final", "minecraft:totem_of_undying", 4, 0, ["hollow_7"],
         [kill("hollowreborn:stalker", 10)], [give("minecraft:netherite_scrap", 2), levels(15)],
         ["Defeat him ten times, and he is gone for good."]),
    ],
    "Kenny's Curse": [
        ("kenny_root", "The Curse Begins", "minecraft:wither_rose", 0, 1, [],
         [advancement("kenny:root")], [levels(1)],
         ["# Kenny",
          "Something joined this world with you.",
          "At first he only watches from far away. Then the warnings start. Then the hunt.",
          "To kill him only buys time. Only the death of the Ender Dragon stops him."]),
        ("k_iron", "Armor Up", "minecraft:iron_chestplate", 1, 1, ["kenny_root"],
         [item("minecraft:iron_chestplate"), item("minecraft:shield")], [levels(3)],
         ["You cannot hide from him for long. Get armor and a shield."]),
        ("k_obsidian", "Obsidian", "minecraft:obsidian", 2, 1, ["k_iron"],
         [item("minecraft:obsidian", 10)], [levels(3)],
         ["Mine obsidian with a diamond pickaxe, or make a portal frame with a bucket."]),
        ("k_nether", "Into the Fire", "minecraft:flint_and_steel", 3, 1, ["k_obsidian"],
         [enter("minecraft:the_nether")], [levels(4)],
         ["He follows you into the Nether. The Nether is no safer."]),
        ("k_fortress", "Fortress", "minecraft:nether_bricks", 4, 0, ["k_nether"],
         [find("betterfortresses:fortress")], [levels(5)],
         ["Find a Nether fortress."]),
        ("k_blaze", "Blaze Rods", "minecraft:blaze_rod", 5, 0, ["k_fortress"],
         [item("minecraft:blaze_rod", 8)], [levels(5)], []),
        ("k_pearls", "Ender Pearls", "minecraft:ender_pearl", 4, 2, ["k_nether"],
         [item("minecraft:ender_pearl", 12)], [levels(5)],
         ["Kill endermen or trade with piglins. Do not look at an enderman in the dark."]),
        ("k_defeat", "Buy Some Time", "minecraft:netherite_sword", 4, 3, ["k_nether"],
         [kill("kenny:kenny")], [give("minecraft:golden_apple", 2), levels(10)],
         ["Defeat Kenny one time. He comes back stronger, but each defeat gives you time."]),
        ("k_totem", "A Terrible Protection", "kenny:kenny_totem", 5, 2, ["k_pearls", "k_defeat"],
         [advancement("kenny:hold_totem")], [levels(8)],
         ["When you defeat Kenny, he can drop his totem. It makes monsters flee, but it is his power."]),
        ("k_eyes", "Eyes of Ender", "minecraft:ender_eye", 6, 1, ["k_blaze", "k_totem"],
         [item("minecraft:ender_eye", 12)], [levels(5)],
         ["Throw one into the air. It flies to the stronghold."]),
        ("k_stronghold", "The Stronghold", "minecraft:end_portal_frame", 7, 1, ["k_eyes"],
         [find("betterstrongholds:stronghold")], [levels(8)],
         ["Find the stronghold and its portal room."]),
        ("k_end", "No Safe Dimension", "minecraft:end_stone", 8, 1, ["k_stronghold"],
         [advancement("kenny:enter_end")], [levels(10)],
         ["Enter the End. He is at his strongest here, and he comes back while the dragon lives."]),
    ],
    "The Burning Dark": [
        ("n_enter", "Still Dark", "minecraft:netherrack", 0, 1, [],
         [enter("minecraft:the_nether")], [levels(3)],
         ["The Nether has no night, but the dark follows you. Incendium makes it larger and harder."]),
        ("n_village", "Piglin Town", "minecraft:gold_block", 1, 0, ["n_enter"],
         [find("incendium:piglin_village")], [levels(5)], []),
        ("n_keep", "The Nether Keep", "minecraft:polished_blackstone_bricks", 1, 2, ["n_enter"],
         [find("nova_structures:nether_keep")], [levels(5)], []),
        ("n_castle", "Forbidden Castle", "minecraft:crying_obsidian", 2, 0, ["n_village"],
         [find("incendium:forbidden_castle")], [levels(8)],
         ["Incendium castles have strong mobs and good loot."]),
        ("n_bastion", "Bastion", "minecraft:gilded_blackstone", 2, 2, ["n_keep"],
         [find("minecraft:bastion_remnant")], [levels(6)], []),
        ("n_sanctum", "Sanctum", "minecraft:soul_lantern", 3, 0, ["n_castle"],
         [find("incendium:sanctum")], [levels(10)], []),
        ("n_reactor", "The Reactor", "minecraft:magma_block", 3, 1, ["n_castle", "n_bastion"],
         [find("incendium:nether_reactor")], [levels(8)], []),
        ("n_netherite", "Netherite", "minecraft:netherite_ingot", 3, 2, ["n_bastion"],
         [item("minecraft:netherite_ingot")], [levels(10)], []),
        ("n_wither", "The Wither", "minecraft:nether_star", 4, 1, ["n_sanctum", "n_reactor", "n_netherite"],
         [kill("minecraft:wither")], [give("minecraft:golden_apple", 4), levels(15)],
         ["Kill the Wither. Build it far from your home."]),
        ("n_lab", "Alchemical Experiments", "minecraft:brewing_stand", 0, 0, ["n_enter"],
         [find("incendium:ruined_lab")], [levels(5)],
         ["Find a ruined lab. The experiments of the piglins went wrong."]),
        ("n_spirit", "Apparitions", "minecraft:soul_sand", 0, 2, ["n_enter"],
         [advancement("incendium:withered_forest/kill_spirit")], [levels(5)],
         ["Kill a restless spirit in the withered forest."]),
        ("n_conquer", "The Conqueror", "minecraft:golden_sword", 2, 1, ["n_castle"],
         [advancement("incendium:ash_barrens/conquer_castle")], [levels(10)],
         ["Kill every piglin in a forbidden castle."]),
        ("n_vault", "Vault Hunter", "minecraft:quartz_block", 4, 0, ["n_sanctum"],
         [advancement("incendium:quartz_flats/sanctum/vault_hunter")], [levels(10)],
         ["Get into the vault of the sanctum and kill its guards."]),
        ("n_sentry", "Not a Blaze", "minecraft:blaze_powder", 5, 2, ["n_netherite"],
         [advancement("incendium:infernal_dunes/pipeline/kill_sentry")], [levels(8)],
         ["Kill a sentry of the pipeline in the infernal dunes."]),
        ("n_inferno", "Fallen to Ashes", "minecraft:fire_charge", 5, 1, ["n_wither"],
         [advancement("incendium:infernal_dunes/inferno/kill")],
         [give("minecraft:enchanted_golden_apple"), levels(20)],
         ["Give a nether star to the altar in the infernal dunes. The Hovering Inferno comes. Kill it."]),
        ("n_port", "The Nether Port", "minecraft:chain", 1, 3, ["n_keep"],
         [find("#nova_structures:nether_port")], [levels(5)], []),
        ("n_donjon", "Piglin Donjon", "minecraft:blackstone", 2, 3, ["n_port"],
         [find("#nova_structures:piglin_donjon")], [levels(6)], []),
        ("n_skeleton_tower", "The Skeleton Tower", "minecraft:bone_block", 3, 3, ["n_donjon"],
         [find("#nova_structures:nether_skeleton_towers")], [levels(6)], []),
    ],
    "Below": [
        ("dungeon", "Down Below", "minecraft:spawner", 0, 0, [],
         [find("#betterdungeons:better_dungeons")], [levels(4)],
         ["Find a YUNG's dungeon. Bring a lot of light."]),
        ("mineshaft", "Old Tunnels", "minecraft:rail", 1, 0, ["dungeon"],
         [find("#bettermineshafts:better_mineshafts")], [levels(4)], []),
        ("ancient_city", "The Deep Dark", "minecraft:sculk_shrieker", 2, 0, ["mineshaft"],
         [find("minecraft:ancient_city")], [levels(8)],
         ["Find an ancient city. Walk slowly. Do not wake the Warden."]),
        ("echo", "Echoes", "minecraft:echo_shard", 3, 0, ["ancient_city"],
         [item("minecraft:echo_shard", 8)], [levels(6)], []),
        ("recovery", "The Way Back", "minecraft:recovery_compass", 4, 0, ["echo"],
         [item("minecraft:recovery_compass")], [levels(6)],
         ["A recovery compass points to the place where you died."]),
        ("otherside", "The Otherside", "deeperdarker:heart_of_the_deep", 3, 1, ["ancient_city"],
         [enter("deeperdarker:otherside")], [levels(10)],
         ["Kill a Warden. Its heart opens the portal in the ancient city. The Otherside is darker still."]),
        ("ancient_temple", "The Ancient Temple", "deeperdarker:sculk_stone_bricks", 4, 1, ["otherside"],
         [find("deeperdarker:ancient_temple")], [levels(10)],
         ["Find an ancient temple in the Otherside."]),
        ("reinforced", "Reinforced Echoes", "deeperdarker:reinforced_echo_shard", 5, 1, ["ancient_temple"],
         [item("deeperdarker:reinforced_echo_shard", 4)], [levels(10)], []),
        ("resonarium", "Resonarium", "deeperdarker:resonarium_plate", 5, 0, ["recovery", "reinforced"],
         [item("deeperdarker:resonarium_plate", 4)], [levels(12)],
         ["Resonarium gear is the best gear of the deep. Make a full set."]),
        ("all_dungeons", "Every Dungeon", "minecraft:mossy_cobblestone", 0, 1, ["dungeon"],
         [advancement("betterdungeons:all_dungeons")], [give("minecraft:golden_apple"), levels(8)],
         ["Find each kind of YUNG's dungeon: the skeleton, zombie and spider dungeons, and the small ones in both worlds."]),
        ("warden", "Phantom Thief", "minecraft:sculk_catalyst", 2, 1, ["ancient_city"],
         [advancement("deeperdarker:main/kill_warden")], [levels(15)],
         ["Kill the Warden and take its heart. Do not try it alone."]),
        ("explore_otherside", "Echolocation", "deeperdarker:echo_sapling", 3, 2, ["otherside"],
         [advancement("deeperdarker:main/explore_otherside")], [levels(10)],
         ["Visit each biome of the Otherside."]),
        ("sonorous_staff", "Noise Complaint", "deeperdarker:sonorous_staff", 4, 2, ["ancient_temple"],
         [advancement("deeperdarker:main/obtain_sonorous_staff")], [levels(10)], []),
        ("warden_armor", "Cover Me With Sculk", "deeperdarker:warden_chestplate", 6, 1, ["reinforced"],
         [advancement("deeperdarker:main/warden_armor")], [levels(15)],
         ["Wear a full set of Warden armor."]),
        ("sculk_slayer", "Sculk Slayer", "deeperdarker:sculk_bone", 5, 2,
         ["explore_otherside", "sonorous_staff"],
         [advancement("deeperdarker:main/kill_all_sculk_mobs")], [levels(15)],
         ["Kill one of each sculk monster."]),
    ],
    "Trust No One": [
        ("faces", "Faces in the Dark", "minecraft:carved_pumpkin", 0, 0, [],
         [check()], [levels(3)],
         ["# Something in the corner",
          "A face looks at you from a dark corner. When you look back, it is gone.",
          "Sometimes it does not go. Sometimes it comes closer.",
          "Click the box when you have seen it."]),
        ("terror", "Inside Your Head", "minecraft:rotten_flesh", 1, 0, ["faces"],
         [kill("sanity_renewed:sneaking_terror")], [levels(5)],
         ["When your sanity is empty, your mind makes its own monsters. Kill one."]),
        ("stalker", "Rotting Stalker", "minecraft:bone", 2, 0, ["terror"],
         [kill("sanity_renewed:rotting_stalker")], [levels(5)], []),
    ],
    "Dawn": [
        ("dawn", "Break the Curse", "minecraft:dragon_head", 0, 0, [],
         [kill("minecraft:ender_dragon")],
         [give("minecraft:elytra"), give("minecraft:golden_apple", 4), levels(30)],
         ["# Dawn",
          "Kill the Ender Dragon. Kenny's hunt ends with it.",
          "The nights stay long. The others still watch.",
          "But for one morning, the light is yours."]),
    ],
}


def quest_json(chapter, quest):
    (_, title, icon, x, y, deps, tasks, rewards, text) = quest
    right = max(q[3] for q in CHAPTERS[chapter])
    bottom = max(q[4] for q in CHAPTERS[chapter])
    shift = -MARGIN - HALF
    position = [(x - right) * STEP + shift, (y - bottom) * STEP + shift]
    return {
        "display": {
            "icon": {"type": "heracles:item", "item": {"id": icon}},
            "title": json.dumps(title),
            "description": text,
            "groups": {chapter: {"position": position}},
        },
        "settings": {"unlockNotification": True},
        "dependencies": deps,
        "tasks": {f"task{i}": t for i, t in enumerate(tasks)},
        "rewards": {f"reward{i}": r for i, r in enumerate(rewards)},
    }


def quest_files():
    """Return {path under config/heracles: bytes}."""
    files = {"groups.txt": ("\n".join(CHAPTERS) + "\n").encode()}
    ids = set()
    for chapter, quests in CHAPTERS.items():
        folder = "".join(c for c in chapter.lower() if c.isalnum())
        for quest in quests:
            if quest[0] in ids:
                raise SystemExit(f"Two quests have the ID {quest[0]}")
            ids.add(quest[0])
            files[f"quests/{folder}/{quest[0]}.json"] = (
                json.dumps(quest_json(chapter, quest), indent=2) + "\n").encode()
    for chapter, quests in CHAPTERS.items():
        cells = [(q[3], q[4]) for q in quests]
        if len(cells) != len(set(cells)):
            raise SystemExit(f"Two quests in {chapter} have the same position")
        for quest in quests:
            for line in quest[8]:
                # Heracles reads "--" as italic and "__" as underline. A line
                # of "---" alone is a rule.
                if line.strip() != "---" and ("--" in line or "__" in line):
                    raise SystemExit(f"{quest[0]}: '--' or '__' in {line!r}")
    for quests in CHAPTERS.values():
        for quest in quests:
            for dep in quest[5]:
                if dep not in ids:
                    raise SystemExit(f"{quest[0]} needs {dep}, which is not a quest")
    return files
