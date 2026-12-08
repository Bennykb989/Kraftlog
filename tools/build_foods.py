"""Erzeugt foods.json aus dem BLS 4.0 (waistline-bls) plus berechneten Gerichten.
Aufruf: python3 tools/build_foods.py PFAD/waistline_bls_de.json"""
import json, math, sys

KEYS = ['calories','proteins','carbohydrates','sugars','fat','saturated-fat','monounsaturated-fat','polyunsaturated-fat','omega-3-fat','omega-6-fat','cholesterol','fiber','salt','alcohol',
        'vitamin-a','vitamin-b1','vitamin-b2','vitamin-pp','pantothenic-acid','biotin','vitamin-b9','vitamin-b12','vitamin-c','vitamin-d','vitamin-e','vitamin-k',
        'potassium','calcium','phosphorus','magnesium','iron','zinc','iodine']
SHORT = ['kcal','p','c','sug','f','sat','mono','poly','o3','o6','chol','fib','salt','alc','va','b1','b2','b3','b5','b7','b9','b12','vc','vd','ve','vk','k','ca','ph','mg','fe','zn','i']

# Gerichte: Name, Portionsbezeichnung, Zutaten (BLS-Name, Gramm pro Portion)
DISHES = [
 ('Hirschgulasch', 'Portion', [('Hirsch Fleisch, geschmort ohne Fett',180),('Grundsauce dunkel/braun (von Wildbrühe)',120),('Zwiebeln gebraten',40),('Rotwein trocken',20),('Tomatenmark',10),('Rapsöl/Rüböl',8)]),
 ('Hirschgulasch mit Spätzle und Rotkohl', 'Teller', [('Hirsch Fleisch, geschmort ohne Fett',180),('Grundsauce dunkel/braun (von Wildbrühe)',120),('Zwiebeln gebraten',40),('Rotwein trocken',20),('Tomatenmark',10),('Rapsöl/Rüböl',8),('Eierteigwaren gekocht',200),('Rotkohl mit Apfel gedünstet ',150)]),
 ('Hirschgulasch mit Semmelknödel', 'Teller', [('Hirsch Fleisch, geschmort ohne Fett',180),('Grundsauce dunkel/braun (von Wildbrühe)',120),('Zwiebeln gebraten',40),('Rotwein trocken',20),('Tomatenmark',10),('Rapsöl/Rüböl',8),('Semmelknödel gekocht',180)]),
 ('Rehgulasch', 'Portion', [('Reh Keule, geschmort ohne Fett',180),('Grundsauce dunkel/braun (von Wildbrühe)',120),('Zwiebeln gebraten',40),('Rotwein trocken',20),('Tomatenmark',10),('Rapsöl/Rüböl',8)]),
 ('Wildschweingulasch', 'Portion', [('Wildschwein Fleisch, geschmort ohne Fett',180),('Grundsauce dunkel/braun (von Wildbrühe)',120),('Zwiebeln gebraten',40),('Rotwein trocken',20),('Tomatenmark',10),('Rapsöl/Rüböl',8)]),
 ('Schnitzel Wiener Art (vom Schwein)', 'Schnitzel', [('Schweineschnitzel paniert, gebraten',200)]),
 ('Schnitzel Wiener Art mit Pommes frites', 'Teller', [('Schweineschnitzel paniert, gebraten',200),('Pommes frites',200),('Mayonnaise (Fertigprodukt)',20)]),
 ('Paprikaschnitzel / Zigeunerschnitzel', 'Portion', [('Schweineschnitzel natur, gebraten',180),('Gemüsepaprika rot, roh',50),('Gemüsepaprika grün, roh',30),('Zwiebeln gebraten',30),('Tomatensauce aus Tomatenmark',100)]),
 ('Schweinebraten mit Semmelknödel und Sauce', 'Teller', [('Schweinebraten mit Grundsauce dunkel/braun',250),('Semmelknödel gekocht',180)]),
 ('Kasseler mit Sauerkraut und Kartoffelpüree', 'Teller', [('Kasseler Kotelett gebraten',180),('Sauerkraut gedünstet',150),('Kartoffelpüree mit Milch 1,5 % Fett',200)]),
 ('Entrecôte (Rind Hochrippe) gebraten', 'Steak', [('Rind Hochrippe, gebraten ohne Fett (Ofen)',250),('Süßrahmbutter',5)]),
 ('Hähnchen-Curry mit Reis (Chicken Curry)', 'Teller', [('Hähnchenbrustfilet gebraten',130),('Kokosmilch/Kokosnussmilch',100),('Gemüsepaprika rot, roh',50),('Zwiebeln gebraten',30),('Rapsöl/Rüböl',8),('Reis poliert, gekocht',200)]),
 ('Butter Chicken mit Reis', 'Teller', [('Hähnchenbrustfilet gebraten',130),('Tomatensauce aus Tomaten Konserve',100),('Schlagsahne mind. 30 % Fett',40),('Süßrahmbutter',10),('Reis poliert, gekocht',200)]),
 ('Pad Thai mit Hähnchen', 'Teller', [('Reisnudeln gekocht',220),('Hähnchenbrustfilet gebraten',100),('Hühnerei roh',50),('Sojabohnensprossen/Sojabohnenkeimlinge, roh',40),('Erdnuss geröstet',15),('Sojasauce/Sojasoße',15),('Rapsöl/Rüböl',12),('Puderzucker',5),('Limettensaft',5)]),
 ('Ramen mit Schweinebauch und Ei', 'Schüssel', [('Fleischbrühe (Rind)',400),('Eierteigwaren gekocht',180),('Schwein Bauch (wie gewachsen) gekocht',60),('Hühnerei gekocht',50),('Frühlingszwiebel/Lauchzwiebel, roh',10),('Sojasauce/Sojasoße',15)]),
 ('Tacos mit Rinderhack', 'Portion (2 Tacos)', [('Weizentortilla',80),('Rind Hackfleisch, geschmort ohne Fett',90),('Tomate roh',30),('Eisbergsalat roh',20),('Chester (Cheddar) mind. 45 % Fett i. Tr.',20),('Sauerrahm/Saure Sahne, mind. 10 % Fett',20)]),
 ('Poke Bowl mit Lachs', 'Bowl', [('Sushi-Reis (Grundrezept)',180),('Lachs roh',100),('Avocado roh',50),('Sojabohne unreif (Edamame) roh',40),('Gurke roh',40),('Karotte/Möhre, roh',30),('Sojasauce/Sojasoße',10),('Sesam',5)]),
 ('Club Sandwich mit Hähnchen', 'Sandwich', [('Weizenmischtoastbrot getoastet',90),('Hähnchenbrustfilet gebraten',80),('Schwein Frühstücksspeck, Rohpökelware, geräuchert, gebraten ohne Fett (Pfanne)',20),('Hühnerei gekocht',30),('Tomate roh',40),('Eisbergsalat roh',20),('Mayonnaise (Fertigprodukt)',20)]),
 ('Caesar Salad mit Hähnchen', 'Portion', [('Römischer Salat/Romanasalat, roh',150),('Hähnchenbrustfilet gebraten',120),('Caesar-Dressing',40),('Parmesan mind. 30 % Fett i. Tr.',15),('Weizenmischtoastbrot getoastet',25)]),
 ('Spaghetti Bolognese', 'Teller', [('Teigwaren eifrei, gekocht',250),('Bologneser Sauce mit Rinderhackfleisch',180),('Parmesan mind. 30 % Fett i. Tr.',10)]),
 ('Spaghetti Carbonara', 'Teller', [('Eierteigwaren mit Carbonara Sauce',400)]),
 ('Penne all\'arrabbiata', 'Teller', [('Teigwaren eifrei, gekocht',280),('Tomatensauce italienische Art',110),('Olivenöl',8),('Parmesan mind. 30 % Fett i. Tr.',10)]),
 ('Gyros-Teller mit Pommes frites', 'Teller', [('Gyros (Schweinefleisch) gebraten',200),('Pommes frites',150),('Joghurt mild, mind. 3,5 % Fett',50),('Gurke roh',20),('Speisezwiebel roh',20)]),
 ('Lachs mit Reis und Brokkoli', 'Teller', [('Lachs gegrillt',150),('Reis poliert, gekocht',180),('Broccoli gekocht',120),('Olivenöl',5)]),
 ('Hähnchenbrust mit Reis und Gemüse', 'Teller', [('Hähnchenbrustfilet gebraten',180),('Reis poliert, gekocht',200),('Broccoli gekocht',100),('Karotte/Möhre, roh',50),('Rapsöl/Rüböl',5)]),
 ('Rührei aus 3 Eiern', 'Portion', [('Hühnerei roh',180),('Süßrahmbutter',5),('Vollmilch frisch, 3,5 % Fett, pasteurisiert',20)]),
 ('Overnight Oats mit Beeren', 'Glas', [('Hafer Flocken',60),('Vollmilch frisch, 3,5 % Fett, pasteurisiert',150),('Joghurt mild, mind. 3,5 % Fett',60),('Chia-Samen',10),('Honig',10),('Heidelbeere roh',50)]),
 ('Panna Cotta', 'Portion', [('Schlagsahne mind. 30 % Fett',110),('Vollmilch frisch, 3,5 % Fett, pasteurisiert',30),('Puderzucker',12),('Gelatine/Speisegelatine',2)]),
 ('Protein-Porridge mit Banane', 'Schüssel', [('Hafer Flocken',60),('Milch fettarm, frisch, 1,5 % Fett, pasteurisiert',250),('Speisequark Magerstufe, Magerquark < 10 % Fett i. Tr.',100),('Banane roh',100)]),
 ('Magerquark mit Beeren und Honig', 'Schüssel', [('Speisequark Magerstufe, Magerquark < 10 % Fett i. Tr.',250),('Heidelbeere roh',80),('Honig',10)]),
]

def r(v):
    if v is None: return None
    if v == 0: return 0
    d = 3 - int(math.floor(math.log10(abs(v)))) - 1
    x = round(v, max(0, d)); return int(x) if x == int(x) else x

src = json.load(open(sys.argv[1]))['foodList']
by = {i['name']: i for i in src}
foods = [[i['name'], i.get('brand') or '', i.get('uniqueId')] + [r(i['nutrition'].get(k)) for k in KEYS] for i in src]
por = {}
for n, (name, plabel, ing) in enumerate(DISHES, 1):
    tot = sum(g for _, g in ing); vals = []
    for k in KEYS:
        known = [(by[x]['nutrition'].get(k), g) for x, g in ing]
        vals.append(None if all(v is None for v, _ in known) else r(sum((v or 0) * g / 100 for v, g in known) / tot * 100))
    fid = 'G%02d' % n
    foods.append([name, 'Gericht (berechnet)', fid] + vals)
    por[fid] = [[plabel, tot]]
foods.sort(key=lambda x: x[0].lower())
json.dump({'src': 'Max Rubner-Institut (2025): Bundeslebensmittelschlüssel (BLS), Version 4.0. Karlsruhe. CC BY 4.0',
           'keys': SHORT, 'foods': foods, 'por': por,
           'recipes': {('G%02d' % n): [[x, g] for x, g in ing] for n, (_, _, ing) in enumerate(DISHES, 1)}},
          open('foods.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(foods), 'Lebensmittel,', len(DISHES), 'Gerichte')
