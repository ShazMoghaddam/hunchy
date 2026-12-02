"""Questions from World in Charts (https://github.com/ShazMoghaddam/world-in-charts), Shaz Moghaddam's researched
top 10 lists of the natural and built world: mountains, volcanoes, waterfalls, canyons, caves, bridges, buildings,
islands, lakes, rivers, deserts, ice caps, ocean trenches, temperature records, rainforests, coral reefs, trees,
long-lived animals, museums and impact craters.

World in Charts was the first check. Each question was then checked again against the source it links to, which
states the answer. Entries World in Charts marks as disputed (the oldest cities, the oldest-tree claims, the exact
length of the Nile) are only used where every source agrees, and the question says so. Anything that can change,
like a record or a ranking, carries an as-of date.
"""

from . import Category, wiki

land = Category("landmarks", prefix="landmarks5")
geo = Category("geography", prefix="geography5")
nature = Category("nature", prefix="nature5")
art = Category("art", prefix="art5")
space = Category("space", prefix="space5")

CHECKED = "2026-11"

ISLANDS = ("Britannica: The largest islands in the world", "https://www.britannica.com/list/the-largest-islands-in-the-world")
BUILDINGS = wiki("List of tallest buildings")
CAVES = wiki("List of longest caves")
LAKE_DEPTHS = wiki("List of lakes by depth")
TALL_TREES = wiki("List of tallest trees")
MOUNTAINS = wiki("List of highest mountains on Earth")
MUSEUMS = ("The Art Newspaper: The world's most visited museums in 2025",
           "https://www.theartnewspaper.com/2026/03/31/exclusive-the-worlds-100-most-visited-museums-in-2025-new-museums-a-big-hit-with-visitors")
WMO = ("World Meteorological Organization: weather and climate extremes", "https://public.wmo.int/sites/default/files/2025-07/Table_Records_25Jul2025.pdf")
REEFS = ("World Population Review: Countries with coral reefs, from the UN World Atlas of Coral Reefs",
         "https://worldpopulationreview.com/country-rankings/countries-with-coral-reefs")
DESERTS = wiki("List of deserts by area")
BRIDGES = wiki("List of longest bridges")
RIVERS = wiki("List of river systems by length")
TRENCHES = wiki("Oceanic trench")
VOLCANOES = wiki("List of volcanoes by elevation")
WATERFALLS = wiki("List of waterfalls by height")


# Mountains ---------------------------------------------------------------------------------------------
land.choice("Which is the third-highest mountain in the world?", "Kangchenjunga", ["Lhotse", "Makalu", "Annapurna"],
            "Kangchenjunga, on the border of Nepal and India, is 8,586 metres tall. Only Everest and K2 are higher.",
            MOUNTAINS, difficulty=3)
land.yes_no("Are all ten of the world's highest mountains in Asia?", True,
            "All ten are in the Himalaya and the Karakoram. In fact every mountain over 7,000 metres is in Asia.",
            MOUNTAINS, difficulty=1)
land.choice("K2, the second-highest mountain on Earth, is in which mountain range?", "The Karakoram", ["The Himalaya", "The Hindu Kush", "The Alps"],
            "The Karakoram has four of the fourteen 8,000-metre peaks. All the others, Everest included, are in the Himalaya.",
            wiki("K2"), difficulty=2)
land.higher_lower("Lhotse is the fourth-highest mountain in the world. Does it rise more or less than 1,000 metres above the pass that joins it to Everest?", False,
                  "Only about 610 metres. Lhotse is so closely joined to Everest by the South Col that it's barely a separate mountain.",
                  wiki("Lhotse"), labels=("More", "Less"), difficulty=3)
land.choice("How many of the world's ten highest mountains are in Nepal, or on its border?", "8", ["3", "5", "10"],
            "Only two of the ten are elsewhere. Several of Nepal's giants sit right on its borders, shared with its neighbours.",
            MOUNTAINS, difficulty=3)
land.yes_no("In 2020, did China and Nepal announce that Mount Everest is slightly taller than the old figure of 8,848 metres?", True,
            "Teams from both countries measured it at 8,848.86 metres, 86 cm more than before. That's the height of the snow on top.",
            wiki("Mount Everest"), difficulty=2)
land.choice("Nanga Parbat, one of the ten highest mountains on Earth, is in which country?", "Pakistan", ["India", "Nepal", "Bhutan"],
            "It stands almost alone at the western end of the Himalaya, rising 8,126 metres.",
            wiki("Nanga Parbat"), difficulty=3)
land.choice("Annapurna, one of the world's ten highest mountains, is in which country?", "Nepal", ["Bhutan", "India", "Pakistan"],
            "At 8,091 metres it's the tenth highest. In 1950 it became the first 8,000-metre peak ever climbed.",
            wiki("Annapurna"), difficulty=2)
land.yes_no("Is Makalu one of the five highest mountains in the world?", True,
            "It's fifth, at 8,485 metres, and stands just 19 km from Everest.",
            wiki("Makalu"), difficulty=2)

# Volcanoes ---------------------------------------------------------------------------------------------
land.choice("Which is the highest active volcano on Earth?", "Ojos del Salado", ["Kilimanjaro", "Mount Fuji", "Mount Etna"],
            "Ojos del Salado, in the Atacama Desert, is about 6,880 metres tall. It last erupted around 750 CE, but still gives off gas.",
            wiki("Ojos del Salado"), difficulty=3)
land.choice("Ojos del Salado, the highest active volcano on Earth, sits on the border of Chile and which country?", "Argentina", ["Peru", "Bolivia", "Ecuador"],
            "It's in the Andes, at the edge of the Atacama, one of the driest places on Earth.",
            wiki("Ojos del Salado"), difficulty=2)
land.yes_no("Is the top of Chimborazo, a volcano in Ecuador, the farthest point on Earth from the planet's centre?", True,
            "Earth bulges at the Equator, and Chimborazo sits almost on it. So its summit is about 2 km farther from Earth's centre than Everest's.",
            wiki("Chimborazo"), difficulty=2)
land.choice("On which Andean volcano were three Inca mummies found in 1999, perfectly preserved by the cold?", "Llullaillaco", ["Cotopaxi", "Chimborazo", "Aconcagua"],
            "At 6,739 metres, Llullaillaco is also the highest volcano anyone has seen erupt, in 1877.",
            ("NASA Earth Observatory: Parque Nacional Llullaillaco", "https://science.nasa.gov/earth/earth-observatory/parque-nacional-llullaillaco-72520/"),
            difficulty=3)
land.yes_no("Are all ten of the world's highest active volcanoes in the Andes?", True,
            "All ten are in the Andes of South America, most of them in or near the Atacama Desert.",
            VOLCANOES, difficulty=2)
land.higher_lower("Kilimanjaro is about 5,895 metres tall. Is Ojos del Salado, the highest active volcano, higher or lower?", True,
                  "Higher, by nearly a kilometre: it's about 6,880 metres. Kilimanjaro is the highest mountain in Africa, but the Andes are taller.",
                  wiki("Ojos del Salado"), difficulty=2)

# Waterfalls --------------------------------------------------------------------------------------------
land.higher_lower("Angel Falls drops 979 metres in all. Is its longest single drop more or less than 800 metres?", True,
                  "More: it plunges 807 metres in one go, the longest uninterrupted drop of any waterfall.",
                  wiki("Angel Falls"), labels=("More", "Less"), difficulty=3)
land.choice("Which is the tallest waterfall in Europe?", "Vinnufossen", ["Krimml Falls", "Gavarnie Falls", "Rhine Falls"],
            "It tumbles about 860 metres down a mountainside in Norway. The famous Rhine Falls in Switzerland is only 23 metres high.",
            wiki("Vinnufossen"), difficulty=3)
land.choice("Tugela Falls, usually ranked the world's second-tallest waterfall, is in which country?", "South Africa", ["Kenya", "Zimbabwe", "Tanzania"],
            "It falls about 948 metres in five steps in the Drakensberg mountains. One survey says it may even beat Angel Falls, but that isn't widely accepted.",
            wiki("Tugela Falls"), difficulty=2)
land.true_false("Two of the world's ten tallest waterfalls pour down sea cliffs on the Hawaiian island of Molokai.", True,
                "Olo'upena Falls and Pu'uka'oku Falls drop about 900 and 840 metres. You can only see them from the sea or the air.",
                WATERFALLS, difficulty=2)
land.higher_lower("Browne Falls in New Zealand is 836 metres tall. Is that taller or shorter than the Burj Khalifa?", True,
                  "Taller, by just 8 metres. It's the tenth-tallest waterfall in the world.",
                  wiki("Browne Falls"), labels=("Taller", "Shorter"), difficulty=2)
land.choice("Angel Falls pours off the edge of what?", "A flat-topped mountain called a tepui", ["A glacier", "The rim of a volcano", "A sea cliff"],
            "It falls from Auyán-tepui in Venezuela. Tepuis are huge table mountains with sheer sides.",
            wiki("Angel Falls"), difficulty=3)

# Canyons -----------------------------------------------------------------------------------------------
land.yes_no("Is the Grand Canyon the deepest canyon in the world?", False,
            "It's about 1.8 km deep. The Yarlung Tsangpo canyon in Tibet goes down about 6,000 metres, more than three times as deep.",
            wiki("Yarlung Tsangpo Grand Canyon"), difficulty=1)
land.choice("Which canyon is usually named the deepest in the world?", "The Yarlung Tsangpo Grand Canyon", ["The Grand Canyon", "Colca Canyon", "Copper Canyon"],
            "It curls around the mountain Namcha Barwa in Tibet. Measuring canyons is tricky, but it tops most lists.",
            wiki("Yarlung Tsangpo Grand Canyon"), difficulty=3)
land.choice("Peru's Colca Canyon, almost twice as deep as the Grand Canyon, is famous for which giant birds?", "Andean condors", ["Bald eagles", "Albatrosses", "Pelicans"],
            "Visitors gather at a lookout called Cruz del Cóndor to watch them glide on warm air rising from the canyon.",
            wiki("Colca Canyon"), difficulty=2)
land.choice("Which country has Europe's deepest canyon, cut by the Tara River?", "Montenegro", ["Norway", "Switzerland", "Greece"],
            "The Tara River Canyon is about 1,300 metres deep, in Durmitor National Park.",
            wiki("Tara River Canyon"), difficulty=3)
land.choice("Tiger Leaping Gorge, one of the world's deepest canyons, is in which country?", "China", ["Nepal", "India", "Vietnam"],
            "It's on the Jinsha River in Yunnan. Legend says a tiger escaped a hunter by leaping across it at its narrowest point.",
            wiki("Tiger Leaping Gorge"), difficulty=2)

# Caves -------------------------------------------------------------------------------------------------
land.choice("Which is the longest known cave in the world?", "Mammoth Cave", ["Son Doong", "Carlsbad Caverns", "Jewel Cave"],
            "Its mapped passages add up to about 686 km, and cavers keep finding more. Son Doong in Vietnam is the biggest single cave passage, not the longest.",
            CAVES, difficulty=2, as_of=CHECKED)
land.higher_lower("Do the mapped passages of Mammoth Cave add up to more or less than 600 km?", True,
                  "More: about 686 km, over 140 km more than any other known cave.",
                  CAVES, labels=("More", "Less"), difficulty=3, as_of=CHECKED)
land.choice("In which US state is Mammoth Cave?", "Kentucky", ["Tennessee", "New Mexico", "Arizona"],
            "It's a national park and a UNESCO World Heritage Site. People have been exploring it for thousands of years.",
            wiki("Mammoth Cave National Park"), difficulty=2)
land.yes_no("Is the longest known underwater cave in Mexico?", True,
            "Ox Bel Ha, on the Yucatán Peninsula, has over 540 km of flooded passages. They were dry during the last Ice Age, when sea levels were lower.",
            wiki("Sistema Ox Bel Ha"), difficulty=2, as_of=CHECKED)
land.choice("Optymistychna, one of the longest caves on Earth, is unusual because it formed in which rock?", "Gypsum", ["Limestone", "Granite", "Lava"],
            "Most big caves are carved out of limestone. This one, in western Ukraine, is the longest gypsum cave known.",
            wiki("Optymistychna Cave"), difficulty=3)
land.yes_no("Are two of the world's ten longest caves in the US state of South Dakota?", True,
            "Jewel Cave and Wind Cave, both in the Black Hills. Jewel Cave alone has over 350 km of passages.",
            CAVES, difficulty=2, as_of=CHECKED)

# Bridges -----------------------------------------------------------------------------------------------
land.choice("In which country is the longest bridge in the world?", "China", ["Japan", "The United States", "Thailand"],
            "The Danyang to Kunshan Grand Bridge, on the Beijing to Shanghai high-speed railway, is about 165 km long. China has five of the ten longest.",
            BRIDGES, difficulty=2, as_of=CHECKED)
land.higher_lower("The world's longest bridge carries a railway in China. Is it more or less than 100 km long?", True,
                  "More: about 165 km. It's mostly a long viaduct over rice paddies, rivers and lakes.",
                  wiki("Danyang–Kunshan Grand Bridge"), labels=("More", "Less"), difficulty=2)
land.choice("What does the longest bridge in the world carry?", "A high-speed railway", ["A motorway", "A water pipeline", "A canal"],
            "Seven of the ten longest bridges are railway viaducts. Building on stilts saves land and keeps the track level.",
            wiki("Danyang–Kunshan Grand Bridge"), difficulty=2)
land.choice("Which American bridge is the longest to run without a break over water?", "The Lake Pontchartrain Causeway", ["The Golden Gate Bridge", "The Brooklyn Bridge", "The Mackinac Bridge"],
            "It crosses a lake in Louisiana for about 38 km. In the middle you can't see land in either direction.",
            wiki("Lake Pontchartrain Causeway"), difficulty=3)
land.choice("The world's longest road bridge, the Bang Na Expressway, is in which city?", "Bangkok", ["Shanghai", "Manila", "Kuala Lumpur"],
            "It's an elevated six-lane road about 54 km long.",
            wiki("Bang Na Expressway"), difficulty=3, as_of=CHECKED)

# Skyscrapers -------------------------------------------------------------------------------------------
land.choice("In which city is Merdeka 118, the world's second-tallest building?", "Kuala Lumpur", ["Singapore", "Jakarta", "Shanghai"],
            "It's 678.9 metres tall, to the tip of its spire. Kuala Lumpur also has the Petronas Towers.",
            BUILDINGS, difficulty=2, as_of=CHECKED)
land.yes_no("One World Trade Center in New York is 1,776 feet tall. Was that number chosen for a famous year?", True,
            "1776 is the year of American independence. In metres it's 541.3, seventh tallest in the world.",
            wiki("One World Trade Center"), difficulty=2)
land.choice("Roughly how tall is the Shanghai Tower, the world's third-tallest building?", "632 metres", ["432 metres", "532 metres", "732 metres"],
            "It twists as it rises, which cuts the force of the wind on it by about a quarter.",
            wiki("Shanghai Tower"), difficulty=3, as_of=CHECKED)
land.choice("How many of the world's ten tallest buildings are in China?", "5", ["2", "3", "7"],
            "Five, more than any other country. The other five are in the UAE, Malaysia, Saudi Arabia, South Korea and the United States.",
            BUILDINGS, difficulty=3, as_of=CHECKED)
land.choice("In which city is Lotte World Tower, one of the ten tallest buildings in the world?", "Seoul", ["Busan", "Tokyo", "Taipei"],
            "It's 554.5 metres tall, with a glass-floored viewing deck near the top.",
            wiki("Lotte World Tower"), difficulty=2, as_of=CHECKED)
land.choice("In which Chinese city is the Ping An Finance Center, one of the world's five tallest buildings?", "Shenzhen", ["Hong Kong", "Beijing", "Shanghai"],
            "It's 599.1 metres tall. Shenzhen was a small town until 1980, when it became China's first special economic zone.",
            wiki("Ping An Finance Center"), difficulty=3, as_of=CHECKED)
land.higher_lower("Which is taller: the Shanghai Tower or One World Trade Center?", True,
                  "The Shanghai Tower, by about 90 metres. It's third in the world; One World Trade Center is seventh.",
                  BUILDINGS, labels=("The Shanghai Tower", "One World Trade Center"), difficulty=2)


# Islands -----------------------------------------------------------------------------------------------
geo.choice("Which is the second-largest island in the world?", "New Guinea", ["Borneo", "Madagascar", "Great Britain"],
           "New Guinea is about 821,000 km². It's split between Indonesia and Papua New Guinea.",
           ISLANDS, difficulty=3)
geo.choice("Which island is shared by three countries: Indonesia, Malaysia and Brunei?", "Borneo", ["Sumatra", "New Guinea", "Java"],
           "Borneo is the third-largest island in the world, and home to orangutans and some of the oldest rainforest on Earth.",
           wiki("Borneo"), difficulty=2)
geo.choice("Great Britain is the largest island in Europe. Where does it rank in the world?", "9th", ["3rd", "5th", "15th"],
           "It's about 209,000 km², just behind Canada's Victoria Island and ahead of Ellesmere Island.",
           ISLANDS, difficulty=3)
geo.higher_lower("Is Greenland bigger or smaller than the next two largest islands, New Guinea and Borneo, put together?", True,
                 "Bigger: Greenland is about 2.17 million km², the other two together about 1.57 million.",
                 ISLANDS, labels=("Bigger", "Smaller"), difficulty=2)
geo.choice("Honshu, the seventh-largest island in the world, belongs to which country?", "Japan", ["Indonesia", "The Philippines", "South Korea"],
           "Honshu is Japan's main island, home to Tokyo, Osaka and Mount Fuji.",
           ISLANDS, difficulty=1)
geo.higher_lower("Is Great Britain bigger or smaller than Honshu, Japan's main island?", False,
                 "Smaller, by about 18,500 km². Honshu is seventh in the world, Great Britain ninth.",
                 ISLANDS, labels=("Bigger", "Smaller"), difficulty=3)
geo.choice("Madagascar, the fourth-largest island in the world, is in which ocean?", "The Indian Ocean", ["The Atlantic", "The Pacific", "The Southern Ocean"],
           "It lies off the east coast of Africa. Around 90% of its wildlife is found nowhere else, including every kind of lemur.",
           ISLANDS, difficulty=1)
geo.choice("Which country has three of the world's ten largest islands?", "Canada", ["Russia", "Indonesia", "Norway"],
           "Baffin, Victoria and Ellesmere islands, all in the Arctic. Indonesia has parts of three more, but shares two of them.",
           ISLANDS, difficulty=3)
geo.yes_no("Is Australia usually counted as the largest island in the world?", False,
           "It's counted as a continent, which is why Greenland is called the largest island.",
           ISLANDS, difficulty=1)
geo.choice("Sumatra, the sixth-largest island in the world, belongs to which country?", "Indonesia", ["Malaysia", "The Philippines", "Thailand"],
           "Indonesia is made up of more than 17,000 islands. Sumatra is home to tigers, rhinos and orangutans.",
           wiki("Sumatra"), difficulty=2)

# Lakes -------------------------------------------------------------------------------------------------
geo.choice("Which is the second-deepest lake in the world?", "Lake Tanganyika", ["Lake Victoria", "Lake Superior", "Lake Titicaca"],
           "It's about 1,470 metres deep, second only to Lake Baikal. It's also the longest freshwater lake, at about 670 km.",
           LAKE_DEPTHS, difficulty=3)
geo.yes_no("Lake Baikal is only the seventh-largest lake by area. Does it still hold more fresh water than any other lake?", True,
           "It's so deep, over 1,600 metres, that it holds about a fifth of all the unfrozen fresh water on Earth's surface.",
           wiki("Lake Baikal"), difficulty=2)
geo.choice("Crater Lake, the deepest lake in the United States, is in which state?", "Oregon", ["Washington", "California", "Idaho"],
           "It fills the crater of a volcano that collapsed about 7,700 years ago, and is about 594 metres deep.",
           LAKE_DEPTHS, difficulty=3)
geo.yes_no("Is there a huge lake hidden under about 4 km of ice in Antarctica?", True,
           "Lake Vostok is about 250 km long. It's been sealed off from the air for millions of years.",
           wiki("Lake Vostok"), difficulty=2)
geo.choice("Which is the only one of the five Great Lakes entirely inside the United States?", "Lake Michigan", ["Lake Superior", "Lake Huron", "Lake Erie"],
           "The other four are shared with Canada. Michigan is the largest lake that lies wholly within one country.",
           wiki("Lake Michigan"), difficulty=2)
geo.yes_no("Are Lake Michigan and Lake Huron joined, so that some geographers count them as one lake?", True,
           "They meet at the Straits of Mackinac and share the same water level. Counted together, they'd be the largest freshwater lake on Earth.",
           wiki("Lake Michigan–Huron"), difficulty=2)
geo.choice("Issyk-Kul, one of the deepest lakes on Earth, is high in the mountains of which country?", "Kyrgyzstan", ["Kazakhstan", "Mongolia", "Nepal"],
           "It's about 668 metres deep and never freezes, even though it's 1,600 metres up in the Tian Shan mountains.",
           LAKE_DEPTHS, difficulty=3)
geo.choice("Which is the deepest lake in North America?", "Great Slave Lake", ["Lake Superior", "Crater Lake", "Lake Tahoe"],
           "It's in Canada's Northwest Territories and reaches about 614 metres. Crater Lake is a close second.",
           LAKE_DEPTHS, difficulty=3)
geo.choice("Lake Tanganyika is shared by four countries. Which of these is NOT one of them?", "Kenya", ["Tanzania", "Burundi", "Zambia"],
           "The fourth is the Democratic Republic of the Congo. Kenya shares Lake Victoria instead.",
           wiki("Lake Tanganyika"), difficulty=3)
geo.higher_lower("Is the Caspian Sea bigger or smaller than the whole of Germany?", True,
                 "Bigger: the Caspian covers about 370,000 km² or more, depending on its water level, and Germany about 357,000.",
                 wiki("Caspian Sea"), labels=("Bigger", "Smaller"), difficulty=3)
geo.yes_no("Is Lake Malawi also known as Lake Nyasa?", True,
           "It's called Lake Nyasa in Tanzania and Lago Niassa in Mozambique. It has more kinds of fish than any other lake.",
           wiki("Lake Malawi"), difficulty=2)
geo.choice("Great Bear Lake, one of the ten largest lakes on Earth, is in which country?", "Canada", ["Russia", "The United States", "Finland"],
           "It's the largest lake entirely inside Canada, and sits on the Arctic Circle.",
           wiki("Great Bear Lake"), difficulty=2)

# Rivers ------------------------------------------------------------------------------------------------
geo.yes_no("Is the Yangtze the longest river that flows through only one country?", True,
           "It runs about 6,300 km through China, from the Tibetan Plateau to Shanghai.",
           wiki("Yangtze"), difficulty=2)
geo.choice("Which of these rivers is the longest?", "The Mississippi–Missouri", ["The Congo", "The Yellow River", "The Paraná"],
           "Measured from the source of the Missouri, it's about 6,000 km, fourth in the world. The Yellow River is about 5,460 km.",
           RIVERS, difficulty=3)
geo.yes_no("Do some scientists argue that the Amazon is longer than the Nile?", True,
           "It depends where you say each river starts. Most lists still put the Nile first, but some surveys from Peru make the Amazon longer.",
           wiki("Amazon River"), difficulty=2)
geo.choice("Into which ocean does the Yenisey, one of the world's longest rivers, flow?", "The Arctic Ocean", ["The Pacific", "The Indian Ocean", "The Atlantic"],
           "It flows north through Siberia. Its longest branch starts in Mongolia and passes through Lake Baikal.",
           wiki("Yenisey"), difficulty=3)
geo.choice("Which long river forms much of the border between China and Russia?", "The Amur", ["The Yellow River", "The Ob", "The Mekong"],
           "Its name in Chinese means Black Dragon River.",
           wiki("Amur River"), difficulty=3)
geo.higher_lower("The Nile is about 6,650 km long. Is the Congo River more or less than 5,000 km long?", False,
                 "Less: about 4,700 km. But it's the deepest river in the world, over 220 metres deep in places.",
                 wiki("Congo River"), labels=("More", "Less"), difficulty=3)
geo.choice("Which is the Chinese name for the Yellow River?", "Huang He", ["Chang Jiang", "Zhu Jiang", "Lancang"],
           "Huang He means Yellow River, after the yellow silt it carries. Chang Jiang is the Chinese name for the Yangtze.",
           wiki("Yellow River"), difficulty=3)
geo.higher_lower("Is the Mississippi–Missouri river system longer or shorter than the Yangtze?", False,
                 "Shorter, by a few hundred kilometres. The Yangtze is third in the world, the Mississippi–Missouri fourth.",
                 RIVERS, labels=("Longer", "Shorter"), difficulty=3)

# Deserts -----------------------------------------------------------------------------------------------
geo.yes_no("Is the Sahara the largest desert in the world?", False,
           "It's the largest hot desert. A desert just means very little rain or snow falls, so Antarctica and the Arctic are both bigger.",
           DESERTS, difficulty=1)
geo.choice("Which is the second-largest desert in the world?", "The Arctic", ["The Sahara", "The Arabian Desert", "The Gobi"],
           "Antarctica is first and the Arctic second. The Sahara, at about 9 million km², is third.",
           DESERTS, difficulty=3)
geo.choice("Which is the largest desert in the United States?", "The Great Basin", ["The Mojave", "The Sonoran", "The Chihuahuan"],
           "It covers much of Nevada and Utah. It's a cold desert, and most of its snow falls in winter.",
           DESERTS, difficulty=3)
geo.yes_no("Does the Gobi Desert have freezing winters?", True,
           "Summers can top 40 °C, but in winter it can drop below −40 °C, and it sometimes snows on the dunes.",
           wiki("Gobi Desert"), difficulty=1)
geo.choice("The Kalahari Desert covers much of which country?", "Botswana", ["Kenya", "Egypt", "Morocco"],
           "It also spreads into Namibia and South Africa. It gets enough rain in places to be called a semi-desert.",
           wiki("Kalahari Desert"), difficulty=2)
geo.higher_lower("Is the Arabian Desert bigger or smaller than the Gobi?", True,
                 "Bigger: about 2.3 million km² against about 1.3 million.",
                 DESERTS, labels=("Bigger", "Smaller"), difficulty=3)
geo.choice("The Great Victoria, Great Sandy and Gibson deserts are all in which country?", "Australia", ["Namibia", "Chile", "Mongolia"],
           "Australia has ten named deserts. Taken together they cover about a fifth of the country.",
           wiki("Deserts of Australia"), difficulty=1)
geo.choice("The Patagonian Desert is mostly in which country?", "Argentina", ["Chile", "Peru", "Bolivia"],
           "It's the largest desert in the Americas, cold and windy, and sits in the rain shadow of the Andes.",
           wiki("Patagonian Desert"), difficulty=2)

# Ice caps ----------------------------------------------------------------------------------------------
geo.choice("Leaving out the polar regions, the largest glacier on Earth is in which US state?", "Alaska", ["Montana", "Washington", "Colorado"],
           "The Malaspina Glacier spreads out across a flat coastal plain like a giant pancake, bigger than the state of Rhode Island.",
           wiki("Malaspina Glacier"), difficulty=2)
geo.choice("Which Canadian Arctic island has three of the ten largest ice caps on Earth, outside the great ice sheets?", "Ellesmere Island", ["Baffin Island", "Victoria Island", "Newfoundland"],
           "The Northern Ellesmere Icefield, the Prince of Wales Icefield and the Agassiz Ice Cap.",
           wiki("Ellesmere Island"), difficulty=3)
geo.choice("The Southern Patagonian Icefield, the largest in the Southern Hemisphere outside Antarctica, is shared by Chile and which country?", "Argentina", ["Peru", "Bolivia", "Uruguay"],
           "It feeds the Perito Moreno Glacier, famous for great chunks of ice crashing into the lake below.",
           wiki("Southern Patagonian Ice Field"), difficulty=2)
geo.yes_no("Are the ice sheets covering Antarctica and Greenland the only two ice sheets on Earth today?", True,
           "During the last Ice Age there were more, covering much of North America and northern Europe, including Britain.",
           wiki("Ice sheet"), difficulty=2)

# Ocean trenches ----------------------------------------------------------------------------------------
geo.choice("Which trench holds the second-deepest point in the ocean?", "The Tonga Trench", ["The Puerto Rico Trench", "The Java Trench", "The Philippine Trench"],
           "Its Horizon Deep is about 10,800 metres down, just over 100 metres shallower than the bottom of the Mariana Trench.",
           wiki("Tonga Trench"), difficulty=3)
geo.yes_no("Are all ten of the deepest ocean trenches in the Pacific?", True,
           "The Pacific is ringed by places where one plate of Earth's crust dives under another, which is what makes trenches.",
           TRENCHES, difficulty=2)
geo.choice("Where is the deepest point in the Atlantic Ocean?", "The Puerto Rico Trench", ["The Mid-Atlantic Ridge", "Off the coast of Iceland", "Off the coast of Portugal"],
           "It's about 8,400 metres deep. The Mid-Atlantic Ridge is the opposite: an underwater mountain range.",
           wiki("Puerto Rico Trench"), difficulty=3)
geo.yes_no("Did anyone reach the bottom of the Philippine Trench before 2021?", False,
           "The first crewed dive to its deepest point, the Emden Deep, was in March 2021. It's about 10 km down.",
           wiki("Emden Deep"), difficulty=2)

# Temperature records -----------------------------------------------------------------------------------
geo.choice("Where was the hottest air temperature ever officially recorded, 56.7 °C?", "Death Valley, USA", ["Al Aziziyah, Libya", "Mitribah, Kuwait", "Oodnadatta, Australia"],
           "It was recorded at Furnace Creek in July 1913. Libya held the record until 2012, when experts threw out its 1922 reading.",
           ("World Meteorological Organization: Highest temperature", "https://wmo.int/asu-map?map=Temp_001"),
           difficulty=2, as_of=CHECKED)
geo.yes_no("Has a temperature above 15 °C ever been recorded in Antarctica?", True,
           "18.3 °C on the mainland in 2020, and 19.8 °C on Signy Island, just offshore, in 1982.",
           WMO, difficulty=2, as_of=CHECKED)
geo.choice("Which country holds Europe's hottest recorded temperature, 48.8 °C, set in 2021?", "Italy", ["Spain", "Greece", "Portugal"],
           "It was measured near Syracuse, in Sicily, on 11 August 2021.",
           WMO, difficulty=2, as_of=CHECKED)
geo.choice("Asia's coldest recorded temperature, −67.8 °C, was measured in 1892 in which Siberian town?", "Verkhoyansk", ["Murmansk", "Norilsk", "Novosibirsk"],
           "Verkhoyansk also gets very hot summers, so it has one of the widest temperature ranges of anywhere on Earth.",
           WMO, difficulty=3)
geo.higher_lower("Asia's record high is 53.9 °C, set in Kuwait in 2016. Is Australia's record high higher or lower?", False,
                 "Lower: 50.7 °C, at Oodnadatta in South Australia in 1960.",
                 WMO, difficulty=3, as_of=CHECKED)
geo.yes_no("Was the hottest temperature ever recorded on Earth set more than 100 years ago?", True,
           "It was 10 July 1913. Some weather historians doubt the reading, but the World Meteorological Organization still accepts it.",
           ("World Meteorological Organization: Highest temperature", "https://wmo.int/asu-map?map=Temp_001"),
           difficulty=2, as_of=CHECKED)
geo.choice("Africa's hottest recorded temperature, 55 °C, was measured in 1931 in which country?", "Tunisia", ["Egypt", "Sudan", "Algeria"],
           "It was at Kebili, on the edge of the Sahara.",
           WMO, difficulty=3, as_of=CHECKED)

# Rainforests -------------------------------------------------------------------------------------------
geo.choice("Which is the world's second-largest rainforest?", "The Congo rainforest", ["The Daintree", "The forests of Borneo", "The New Guinea rainforest"],
           "It spreads across six countries in Central Africa. The Amazon is still more than three times its size.",
           wiki("Congolian rainforests"), difficulty=2)
geo.yes_no("Is most of the Congo rainforest in the Democratic Republic of the Congo?", True,
           "About 60% of it. It's home to gorillas, forest elephants and bonobos.",
           wiki("Congolian rainforests"), difficulty=2)
geo.yes_no("Does any tropical rainforest grow in Australia?", True,
           "The Daintree in Queensland is one of the oldest rainforests on Earth, around 180 million years old.",
           wiki("Daintree Rainforest"), difficulty=1)

# Coral reefs -------------------------------------------------------------------------------------------
geo.choice("Which country has the most coral reef?", "Indonesia", ["Australia", "The Maldives", "Fiji"],
           "Indonesia has about 51,000 km² of reef, just ahead of Australia, home of the Great Barrier Reef. Figures are from the UN's world map of reefs.",
           REEFS, difficulty=3, as_of="2026")
geo.yes_no("Does France have more coral reef than Fiji or the Maldives?", True,
           "Its reefs are in overseas territories such as New Caledonia and French Polynesia. That puts it fourth in the world.",
           REEFS, difficulty=2)
geo.choice("Which country is built almost entirely on coral atolls?", "The Maldives", ["Fiji", "Sri Lanka", "Mauritius"],
           "Its 1,000 or so islands sit on rings of coral reef. The highest natural point is only about 2.4 metres above sea level.",
           wiki("Maldives"), difficulty=2)


# Trees -------------------------------------------------------------------------------------------------
nature.choice("Which is the biggest kind of tree on Earth by volume?", "The giant sequoia", ["The coast redwood", "The baobab", "The oak"],
              "Redwoods grow taller, but sequoias have far thicker trunks. The biggest, General Sherman, has more wood than any other single tree.",
              wiki("Sequoiadendron giganteum"), difficulty=2)
nature.choice("The yellow meranti is the tallest kind of tropical tree. On which island does the tallest one grow?", "Borneo", ["Madagascar", "New Guinea", "Sri Lanka"],
              "Named Menara, it's about 98 metres tall, in Sabah, Malaysia. It was found using lasers fired from a plane.",
              wiki("Menara (tree)"), difficulty=3)
nature.choice("In 2023, scientists found Asia's tallest known tree, over 100 metres high, in which country?", "China", ["India", "Nepal", "Indonesia"],
              "It's a cypress in a deep canyon in Tibet, measured at 102.3 metres.",
              TALL_TREES, difficulty=3)
nature.choice("The Llangernyw Yew, thought to be 4,000 to 5,000 years old, grows in a churchyard in which country?", "Wales", ["Scotland", "Ireland", "England"],
              "Its age is estimated from the size of its trunk. It's hollow, so its rings can't be counted.",
              wiki("Llangernyw Yew"), difficulty=3)
nature.true_false("Scientists still argue over which living tree is the oldest in the world.", True,
                  "A bristlecone pine called Methuselah has been dated by its rings to over 4,800 years. A cypress in Chile may be older, but that's only an estimate.",
                  wiki("List of oldest trees"), difficulty=2)
nature.choice("The mountain ash, one of the tallest trees on Earth, is a kind of what?", "Eucalyptus", ["Pine", "Oak", "Palm"],
              "It grows in Tasmania and Victoria in Australia. The tallest, Centurion, reached 100.5 metres before a bushfire burned off its top.",
              TALL_TREES, difficulty=2)
nature.higher_lower("Is the tallest known giant sequoia taller or shorter than the tallest coast redwood?", False,
                    "Shorter: about 96 metres against 116. Sequoias win on bulk, redwoods on height.",
                    TALL_TREES, labels=("Taller", "Shorter"), difficulty=2)
nature.yes_no("Is the Sitka spruce, a tree from the Pacific coast of North America, one of the three tallest kinds of tree?", True,
              "The tallest known Sitka spruce is about 100 metres, in the same Californian park as the tallest redwood.",
              TALL_TREES, difficulty=2)

# Long-lived animals ------------------------------------------------------------------------------------
nature.choice("Which is the longest-living mammal known?", "The bowhead whale", ["The blue whale", "The elephant", "The orca"],
              "One was found to be about 211 years old. Its age was worked out from proteins in its eyes.",
              wiki("Bowhead whale"), difficulty=2)
nature.choice("The oldest animal ever found, aged 507, was what?", "A clam", ["A tortoise", "A shark", "A whale"],
              "Scientists named it Ming and counted the yearly growth bands in its shell. It was born in 1499.",
              wiki("Ming (clam)"), difficulty=2)
nature.higher_lower("Jonathan, a giant tortoise, is the oldest known living land animal. Is he thought to be more or less than 150 years old?", True,
                    "More: around 194. He was already fully grown when he arrived on his island home in 1882.",
                    ("Guinness World Records: Oldest land animal (living)", "https://www.guinnessworldrecords.com/world-records/511806-oldest-living-land-animal"),
                    labels=("More", "Less"), difficulty=2, as_of=CHECKED)
nature.choice("Jonathan the tortoise, the oldest known living land animal, lives on which remote British island?", "Saint Helena", ["Ascension Island", "Tristan da Cunha", "The Falkland Islands"],
              "He lives in the grounds of the governor's house. Napoleon was exiled to the same island.",
              wiki("Jonathan (tortoise)"), difficulty=3, as_of=CHECKED)
nature.choice("Which of these fish can live for over 200 years?", "The rougheye rockfish", ["The goldfish", "The salmon", "The cod"],
              "It lives deep in the North Pacific and shows hardly any signs of ageing.",
              wiki("Rougheye rockfish"), difficulty=3)
nature.yes_no("Can a red sea urchin live to about 200 years old?", True,
              "Red sea urchins off the Pacific coast of North America can live that long, and old ones are still able to breed.",
              wiki("Mesocentrotus franciscanus"), difficulty=2)
nature.yes_no("Can a lake sturgeon live for more than 150 years?", True,
              "The oldest known was about 152. These big North American fish have hardly changed since the age of the dinosaurs.",
              wiki("Lake sturgeon"), difficulty=2)


# Museums -----------------------------------------------------------------------------------------------
art.yes_no("Were three London museums among the ten most visited in the world in 2025?", True,
           "The British Museum, Tate Modern and the National Gallery, in a survey by The Art Newspaper.",
           MUSEUMS, difficulty=2)
art.choice("Which Asian museum's visitor numbers jumped by about 70% in 2025, putting it in the world's top five?", "The National Museum of Korea", ["The Tokyo National Museum", "The National Palace Museum in Taipei", "The National Museum of Singapore"],
           "It had about 6.5 million visitors in 2025, up from 3.8 million, ahead of even the British Museum.",
           MUSEUMS, difficulty=3)
art.higher_lower("The Louvre had about 9 million visitors in 2025. Did the British Museum have more or less than 6 million?", True,
                 "More: about 6.4 million, fourth in the world that year.",
                 MUSEUMS, labels=("More", "Less"), difficulty=3)
art.choice("Which Mexico City museum, home of the giant Aztec Sun Stone, had over 5 million visitors in 2025?", "The National Museum of Anthropology", ["The Frida Kahlo Museum", "The Soumaya Museum", "The Templo Mayor Museum"],
           "It was among the ten most visited museums in the world that year.",
           wiki("National Museum of Anthropology (Mexico)"), difficulty=3)
art.higher_lower("Which had more visitors in 2025: Tate Modern or the National Gallery?", True,
                 "Tate Modern, with about 4.5 million against 4.1 million. Both were in the world's top ten.",
                 MUSEUMS, labels=("Tate Modern", "The National Gallery"), difficulty=3)
art.yes_no("Did the Vatican Museums get more visitors than the British Museum in 2025?", True,
           "About 6.9 million against 6.4 million. Only the Louvre had more.",
           MUSEUMS, difficulty=2)


# Impact craters ----------------------------------------------------------------------------------------
space.choice("Which is the largest confirmed asteroid impact crater on Earth?", "Vredefort, South Africa", ["Chicxulub, Mexico", "Sudbury, Canada", "Meteor Crater, USA"],
             "It's about 2 billion years old, so it's also the oldest known. Erosion has worn it down, so its original size is still debated.",
             wiki("Vredefort impact structure"), difficulty=3)
space.choice("The asteroid that wiped out the dinosaurs left a crater under which peninsula?", "The Yucatán Peninsula", ["Florida", "Baja California", "The Iberian Peninsula"],
             "The Chicxulub crater, in Mexico, is buried under the Yucatán and the Gulf of Mexico. The impact was 66 million years ago.",
             wiki("Chicxulub crater"), difficulty=2)
space.yes_no("Is Canada's Manicouagan crater now a giant ring-shaped lake?", True,
             "It's about 70 km across and easy to spot from space. Astronauts call it the eye of Quebec.",
             wiki("Manicouagan Reservoir"), difficulty=2)
space.choice("Sudbury, in Canada, is built around an ancient impact crater. What metal is it famous for mining?", "Nickel", ["Gold", "Silver", "Iron"],
             "The impact, about 1.85 billion years ago, melted the rock and left rich ores behind.",
             wiki("Sudbury Basin"), difficulty=3)
space.higher_lower("The dinosaur-killing impact was 66 million years ago. Is South Africa's Vredefort crater more or less than a billion years old?", True,
                   "More: about 2 billion years, older than any other known crater.",
                   wiki("Vredefort impact structure"), labels=("More", "Less"), difficulty=3)
space.choice("Roughly how wide is the Chicxulub crater, left by the impact that killed off the dinosaurs?", "150 km", ["5 km", "15 km", "1,500 km"],
             "The asteroid itself was about 10 km wide.",
             wiki("Chicxulub crater"), difficulty=2)
space.yes_no("Can you see any sign of Australia's Tookoonooka crater from the ground?", False,
             "It's about 55 km across, but buried under younger rock. It was found by oil explorers using seismic surveys.",
             wiki("Tookoonooka crater"), difficulty=2)


# A few more, kept at the end so the ids above don't shift ------------------------------------------------
land.choice("Cho Oyu, one of the ten highest mountains, sits on the border of Nepal and which country?", "China", ["India", "Bhutan", "Pakistan"],
            "It's 8,188 metres tall, close to Everest, and is often called the easiest 8,000-metre peak to climb.",
            wiki("Cho Oyu"), difficulty=3)
land.yes_no("Is Hells Canyon, on the border of Idaho and Oregon, deeper than the Grand Canyon?", True,
            "It's about 2,400 metres deep against about 1,800, and is often called the deepest river gorge in North America.",
            wiki("Hells Canyon"), difficulty=2)
land.choice("Copper Canyon, a network of six canyons, is in which country?", "Mexico", ["Peru", "The United States", "Chile"],
            "It's in the Sierra Madre mountains, with a famous railway, El Chepe, winding through it.",
            wiki("Copper Canyon"), difficulty=2)
land.choice("Japan's Kita to Yaita Viaduct, one of the longest bridges in the world, carries which famous trains?", "Bullet trains", ["Steam trains", "Freight trains", "Monorail trains"],
            "It carries the Tōhoku Shinkansen north from Tokyo, and opened in 1982, decades before most of the others in the top ten.",
            BRIDGES, difficulty=2)
land.yes_no("Are the Guangzhou CTF Finance Centre and the Tianjin CTF Finance Centre, both among the ten tallest buildings, exactly the same height?", True,
            "Both are 530 metres tall. They're sister towers, built by the same company.",
            BUILDINGS, difficulty=2, as_of=CHECKED)
land.yes_no("Is the Burj Khalifa more than 100 metres taller than any other building?", True,
            "It's 828 metres, about 149 metres taller than the next tallest, Merdeka 118.",
            BUILDINGS, difficulty=2, as_of=CHECKED)
land.choice("Lechuguilla Cave, one of the longest caves in the world, is in which US state?", "New Mexico", ["Arizona", "Texas", "Utah"],
            "It's in Carlsbad Caverns National Park, and its rare crystal formations are so delicate it's closed to the public.",
            CAVES, difficulty=3)
land.choice("Shuanghedong, the third-longest cave known, is in which country?", "China", ["Vietnam", "Mexico", "Slovenia"],
            "It's in Guizhou province, with over 440 km of passages mapped, and it's still growing fast as cavers explore it.",
            CAVES, difficulty=3, as_of=CHECKED)

geo.higher_lower("Is Lake Superior bigger or smaller than Scotland?", True,
                 "Bigger: Lake Superior covers about 82,000 km², Scotland about 78,000.",
                 wiki("Lake Superior"), labels=("Bigger", "Smaller"), difficulty=3)
geo.yes_no("Is the water of the Caspian Sea salty?", True,
           "It's about a third as salty as the ocean. That, and its size, is why it's called a sea even though it's a lake.",
           wiki("Caspian Sea"), difficulty=1)
geo.choice("The Paraná, one of the ten longest rivers on Earth, flows through Brazil, Paraguay and which other country?", "Argentina", ["Chile", "Bolivia", "Peru"],
           "It runs past Rosario and ends in the wide estuary of the Río de la Plata, near Buenos Aires.",
           wiki("Paraná River"), difficulty=2)
geo.choice("Which desert covers most of Saudi Arabia, Yemen and Oman?", "The Arabian Desert", ["The Sahara", "The Thar Desert", "The Gobi"],
           "It's the fifth-largest desert in the world and holds the Empty Quarter, the largest unbroken stretch of sand on Earth.",
           DESERTS, difficulty=1)
geo.choice("Antarctica counts as the largest desert on Earth. Roughly how big is it?", "14 million km²", ["1.4 million km²", "4 million km²", "40 million km²"],
           "That's roughly one and a half times the size of the United States.",
           DESERTS, difficulty=3)
geo.choice("Greenland is the largest island in the world. About how much of it is covered in ice?", "About four-fifths", ["About a quarter", "About half", "All of it"],
           "Its ice sheet is up to 3 km thick. Most people live along the south-west coast, where the land is clear of ice.",
           wiki("Greenland"), difficulty=2)
geo.yes_no("Is Baffin Island, in the Canadian Arctic, more than twice the size of Great Britain?", True,
           "It's about 507,000 km², against about 209,000. It's the fifth-largest island on Earth, but home to only about 13,000 people.",
           ISLANDS, difficulty=2)
geo.true_false("Alexander Island, off the coast of Antarctica, is covered by an ice cap more than twice the size of Wales.", True,
               "Its ice covers about 47,000 km². Wales is about 21,000 km².",
               wiki("Alexander Island"), difficulty=2)
geo.higher_lower("The Amazon rainforest covers about 5.5 million km². Is that bigger or smaller than the whole of India?", True,
                 "Bigger: India is about 3.3 million km². The Amazon spreads across nine countries.",
                 wiki("Amazon rainforest"), labels=("Bigger", "Smaller"), difficulty=2)
geo.choice("What is a lake like Lake Vostok, trapped under thick ice, called?", "A subglacial lake", ["A tarn", "An oxbow lake", "A lagoon"],
           "Hundreds have been found under the Antarctic ice using radar. Vostok is the largest.",
           wiki("Subglacial lake"), difficulty=3)

nature.choice("The tallest tree in the Amazon, an angelim vermelho about 88 metres tall, grows in which country?", "Brazil", ["Peru", "Colombia", "Ecuador"],
              "It was found in 2019 using satellite and laser surveys, on the border of the states of Amapá and Pará.",
              TALL_TREES, difficulty=2)
nature.higher_lower("A Galápagos tortoise is known to have lived to about 177. Is that more or less than the oldest person on record?", True,
                    "More. The oldest person whose age has been proved, Jeanne Calment of France, lived to 122.",
                    wiki("Galápagos tortoise"), labels=("More", "Less"), difficulty=1, as_of=CHECKED)
nature.yes_no("Can the orange roughy, a deep-sea fish, live for about 150 years?", True,
              "The oldest known was about 149. Because they grow so slowly, they were easily overfished in the 1980s and 90s.",
              wiki("Orange roughy"), difficulty=2)
nature.yes_no("Did scientists accidentally kill Ming, the 507-year-old clam, while studying it?", True,
              "It died in 2006 when scientists brought it up from the seabed off Iceland, before anyone knew how old it was.",
              wiki("Ming (clam)"), difficulty=2)

art.choice("Which St Petersburg museum of Russian art had over 5 million visitors in 2025, more than the Hermitage?", "The State Russian Museum", ["The Fabergé Museum", "The Tretyakov Gallery", "The Pushkin Museum"],
           "It was sixth in the world that year. The Tretyakov and the Pushkin are both in Moscow.",
           MUSEUMS, difficulty=3)
art.higher_lower("Did the Metropolitan Museum of Art in New York have more or fewer than 5 million visitors in 2025?", True,
                 "More: about 6 million at its main building on Fifth Avenue, the most of any museum in the Americas that reported.",
                 MUSEUMS, labels=("More", "Fewer"), difficulty=3)
art.yes_no("Shanghai Museum East only opened in 2024. Was it among the ten most visited museums in the world in 2025?", True,
           "It had about 4.6 million visitors in its first full year, eighth in the world.",
           MUSEUMS, difficulty=2)

space.choice("Popigai, one of the largest impact craters on Earth, is in which country?", "Russia", ["Canada", "Australia", "The United States"],
             "It's in Siberia. The impact, about 36 million years ago, squeezed graphite into tiny diamonds, and the crater is full of them.",
             wiki("Popigai crater"), difficulty=3)
space.choice("Acraman, one of the ten largest impact craters on Earth, is in which country?", "Australia", ["Canada", "Mexico", "South Africa"],
             "It's in South Australia, about 590 million years old. Today a salt lake fills its centre.",
             wiki("Acraman crater"), difficulty=3)
