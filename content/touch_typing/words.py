"""Typing Expert: the words students type.

One list of everyday words, in British spelling, written for this site. The
lessons pick from it by letter, so a lesson on E and I only ever uses words
made from the keys met so far. EVERYDAY comes first in frequency lessons and
one minute tests; the rest widen the choice. check() in __init__.py proves the
list: lower case letters only, no word twice, nothing unkind, and enough words
for every lesson.
"""

# The words people type most.
EVERYDAY = """
the and you that was for are with his they this have from one had word but not what all were
when your can said there use each which she how their will other about out many then them these
some her would make like him into time has look two more write see number way could people than
first water been call who now find long down day did get come made may part over new sound take
only little work know place year live back give most very after thing our just name good
sentence great where help through much before line right too mean old any same tell follow came
want show also around form three small set put end does another well large must big even such
because turn here why ask went read need land different home move try kind hand picture again
change off play spell air away animal house point page letter answer found study still learn
should world high every near add food between own below country plant last school father keep
tree never start city earth eye light thought head under story saw left few while along might
close something seem next hard open example begin life always those both paper together got
group often run important until children side feet car mile night walk white sea began grow
took river four carry state once book hear stop without second later miss idea enough eat face
watch far really almost let above girl sometimes mountain cut young talk soon list song being
leave family it is in of to we he be at on as or an by my so if no up do go me us am
"""

# Short words, most of them made from the home row and its neighbours.
SHORT = """
ad as add adds all ask asks alas dad dads fad fads fall falls flask flasks lad lads lass salad
salads sad gas glad flag flags flash dash hash half hall halls has lash sash slash shall glass
gala shed shelf she shield shade shake ice idea hike hide hid high gift give glide guess
said sail sale safe sake salt seal seed seek seen self sell send sent side sigh sign silk
fade fail fair fake fare feed feel fell felt field file fill film find fine fire fish five fix
flea fled flies float flip flood floor flour flow fluid fly foam fold folk fond font fool foot
fork fort fox free fresh fridge fuel full fun fur gain game gap gate gave gaze gear gem ghost giant
glad glow glue goal goat gold golf gone gown grab grade grain grand grass gravy green greet grey grid
grin grip ground guard guest guide gym habit hair hammer happy harp hat hay hedge height hello
hen hero hill hint hobby hold hole honey hood hook hoop hope horn horse hotel hour hug huge hum
ink iron island item jacket jam jar jazz jeans jelly jet jewel job jog join joke jolly judge
jug juice jump jumper jungle junior kettle key kick kite kitten knee knit knock knot koala label
lace ladder lake lamb lamp lane laugh law lawn lay lazy lead leaf leap leek leg lemon lend less level
lick lid lie lift lime link lion lip liquid listen loaf lock loft log look loop lord lose lost lot loud
love low luck lunch lung made magic mail main male map marble march mark market mask mast mat match
maths maze meal meat meet melon melt menu mermaid mess metal milk mind mine mint minus mirror mix
moat model mole moon moss moth mouse mouth mud mug mule music myth nail neat neck nest net
nice noise nod none noon nose note nurse nut oak oar oat ocean odd olive onion orange orbit order otter oven
owl pack paddle paint pair palm pan pancake panda parade parcel park parrot party pasta paste
pasty path patch pause paw pay pea peach peak pear pebble pen pencil penguin pepper perch petal phone
photo piano pie pier pillow pilot pin pine pink pipe pirate pitch pizza plain plan plane plate please
plenty plot plum pocket poem poet pole polite pond pony pool poor porch port post pot potato pouch
pound powder power present press price pride prince print prize problem proof proud pudding puddle
pull pump puppet puppy pure purple purse push puzzle quack quarter queen quest question queue quick
quiet quilt quit quite quiz rabbit race radio raft rail rain raise ram ranch rate raw ray reach
ready real recipe record red reef relax rent repair reply rescue rest rice rich ride ring rise road
roar roast robin rock rocket role roll roof room root rope rose round route row royal rub rug rule ruler rush
"""

# Longer everyday words.
LONGER = """
ability accident account achieve across action activity actor addition address adult advance
adventure advice afternoon agree airport alarm album alphabet already although amazing ambulance
amount ancient angle announce annual apple appear approach apricot aquarium architect arrange arrive
article artist athlete attention audience autumn average avocado badge badger bakery balance balloon banana
bandage basket bathroom battery beautiful become bedroom beetle behind believe belong bench
benefit beside better bicycle biscuit blanket blossom blue boat borrow bottle bottom bounce bowl brain
branch brave bread breakfast breath breeze brick bridge bright brilliant bring brother brown brush
bubble bucket budget build building bulb bundle bus business busy butter butterfly button cabbage
cabin cactus cake calendar calm camel camera camp canal candle canoe capital captain carbon careful carpet
carrot cart cartoon castle catch cause caution cave ceiling celebrate cement centre century cereal certain chain
chair chalk challenge champion chance channel chapter character charge charity chart chase cheap cheer
cheese chef cherry chess chest chicken chilly chimney chocolate choice choose circle circus citizen
classroom clean clear clever cliff climb clock cloth cloud clown club clue coach coast coat cobweb
coconut coffee coin cold collect colour comb comet comfort comic common company compare compass compete
complete concert confident connect consider contain contest continue control conversation cook cool copy
coral corner correct cost cotton couch cough council count couple courage course court cousin cover cow
crab craft crane crayon cream create creature creative credit crew cricket crisp crocodile crowd crown crunch
crystal cube cuddle culture cup cupboard curious curl current curtain curve cushion custom cycle damp dance
danger dark daughter dawn dear decade decide deep deer defend degree delicious deliver delight dentist depend depth
describe desert design desk dessert detail detective develop diamond diary dictionary dinner dinosaur
direction discover discuss distance dive doctor dolphin donkey door double doubt dough downstairs
dozen dragon drain drama draw dream dress drift drink drive drop drum dry duck duty eager eagle early earn easel
east easy echo edge effect effort eight either elbow electric elephant eleven empty energy engine enjoy
enormous enter entire envelope equal equipment escape evening event evidence exact excellent except excite excuse exercise
exhibition exist exit expect expedition expensive experience experiment expert explain explore express extra
extreme fabric factory fairy fairground famous fancy farmer fashion fast favour favourite feather feature festival fetch
fever fiction fifteen fifty figure final finger finish firework flavour flight flower flute focus foggy
football footprint forest forever forget forward fossil fountain fraction fragile frame freedom freeze frequent
friend friendly frog front frost frozen fruit funny furniture future galaxy gallery garage garden garlic
general gentle geography gesture giggle giraffe glimpse globe glove goalkeeper government graceful grammar
grape graph grateful gravity guitar gymnast hamster handle happen harbour harvest headline health heart
heat heavy hedgehog helicopter helmet history holiday horizon hospital hundred hungry hurry iceberg
igloo imagine improve include increase indoors information insect inside instant instead instrument
interest invent invisible invite jigsaw journal journey jumble justice kangaroo karate kayak keyboard
kingdom kitchen knowledge language lantern laptop laundry leader leather lemonade leopard lettuce library
lifeboat lighthouse lightning limit litter lizard lobster local logic lonely lounge lovely loyal luggage machine
magazine magnet majestic manage mango marathon marine marmalade marvellous material meadow measure medal medicine medium
melody member memory message meteor method microscope middle midnight million mineral minute mission mistake mixture
modern moment monkey month monument morning mosaic motion motor movement mushroom musical mustard mystery narrow
nation natural nature nearly necessary necklace needle neighbour nephew nervous network newspaper nightmare nimble
nineteen ninety noisy normal north nothing notice notebook object observe obvious octopus offer officer opinion opposite
orchard orchestra ordinary organise original ostrich outdoors outside oxygen package palace panel parachute parent parliament
particular passage passenger patient pattern pavement peaceful peanut pedal pedestrian perfect perform perhaps
period permission persuade photograph physical picnic pigeon pioneer planet plastic platform playground pleasant
pleasure plumber polar police pollen popcorn popular porridge position positive possible postcard poster
practice practise precious predict prefer prepare pretend pretty previous princess private probably
process produce professor program project promise protect protest provide public pumpkin pupil purpose pyjamas pyramid
quality quantity quarrel rainbow raincoat raspberry rather reason receive recognise recycle reflect refresh region regular
reindeer relative remember remind remove repeat report research respect response responsible restaurant result
return reward rhyme rhythm ribbon riddle risk robot rucksack runner sandwich satellite saucepan sausage scarecrow scarf
scene science scissors score sculpture search season secret section selfish separate serious seventeen
several shadow shallow shampoo shape share sharp sheep shelter shine ship shirt shiver shoe shop short shoulder
shout shower signal silence silent silly silver similar simple since sister sixteen skateboard skeleton
sketch skill skip sky sleep slice slide slight slip slope slow smart smell smile smooth snack snail snake snow soap
social sock soft soil solar soldier solid solution solve somebody somewhere soup south space spare spark speak special
speech speed spend spider spin spinach spirit splash splendid spoon sport spot spray spread spring square squash squeeze
squirrel stable stage stair stamp stand standard star station statue steady steam steel steep steer stem step stick sticker stir
stone storm straight strange straw stream street strength stretch string strong student submarine subject
success sudden sugar suggest suitcase summer sunflower sunlight sunny sunrise sunset support suppose sure surface surprise
surround survey swallow sweater sweep sweet swift swim swing switch sword syllable symbol system table tablet tackle tail tale
talent tall tambourine target taste taught teach teacher team teaspoon telescope temperature temple tennis tent term terrific
thank theatre theme thick thin thirsty thirteen thirty thousand thread throat throne throw thumb thunder ticket tide tidy tiger timber
tiny title toast today toe tomato tomorrow tongue tonight tool tooth torch tortoise total touch tough tour towel tower town toy
track tractor trade tradition traffic trail train translate transport travel treasure treat triangle trick trip trouble
trousers trumpet trust truth tube tulip tune tunnel turkey turtle twelve twenty twice twin type umbrella uncle understand
unicorn uniform universe unusual upstairs urgent useful usual vacuum valley value van vanilla vase vegetable vehicle velvet very
village vinegar violin visit visitor voice volcano volunteer vote voyage waffle wagon waiter wallet walnut walrus wander warm warn wash
wasp waterfall wave wax weak wealth wear weather web wedding week weekend weigh weight welcome west wet whale wheat wheel wheelbarrow
whether whisper whistle whole wide width wild willow win wind window winner winter wire wise wish wizard wolf wonder wonderful
wood wool woolly workshop worry worth wrap wrist wrong yacht yawn yellow yesterday yet yoghurt yolk zebra zero zigzag zip zone zoo zoom
exam axe box taxi exist boxer foxes mixed sixth toxic waxy relaxing extra excited expand explode extend exotic
bronze buzz cosy dizzy drizzle fizz fuzzy glaze grizzly hazard hazel horizon lazily puzzled sizzle snooze trapeze
velocity verb verse vet vivid volume vowel vault visual victory vine oval river seven shiver silver swerve twelve
equator equip quaint quality quarry quay quench quirky sequence squeak squeal squid acquire banquet
"""

# Computing words, the ones on this site's lessons.
COMPUTING = """
algorithm analogue animation application archive array assembly attribute backup bandwidth binary bitmap
boolean browser buffer byte bytecode cable cache capacity casting cell character checksum client cloud code
column command compiler compress computer concatenate condition constant copyright counter cursor cyber
data database debug decimal decomposition decrypt default denary desktop device digital directory display
document domain download driver email embedded encrypt error ethernet execute expression file filter firewall
flowchart folder format function gateway gigabyte graphics hacker hardware hexadecimal host hyperlink icon
identifier image index input instruction integer interface internet interpreter iteration joystick kernel keyboard
keyword kilobyte laptop latency layer library link list login loop malware megabyte memory merge metadata
microphone microprocessor module monitor motherboard mouse network nibble node offline online operator output overflow
packet parameter parity password phishing pixel platform pointer portable printer processor program protocol
pseudocode python query queue random record recursion register resolution robot router runtime scanner
screen script search security selection sensor sequence server simulation software sound source speaker spreadsheet
stack statement storage string structure subroutine switch syntax tablet template terabyte text token topology
transistor truncate update upload user username validate variable vector version video virtual virus volatile website
wireless wizard
"""

# Words with a doubled letter, for the doubles lesson.
DOUBLES = """
letter better happy summer winner dinner hammer rabbit yellow follow bubble middle puddle kettle bottle
button cotton pepper puppet coffee toffee giraffe balloon baboon football classroom address across possible
success lesson session access connect channel tunnel announce arrive carrot cherry mirror sorry tomorrow
different difficult suggest luggage bigger beginner running swimming stopping planning recommend immediate
accommodation committee millennium parallel necessary
"""

# Contractions and possessives, for the apostrophe lesson.
APOSTROPHES = """
it's don't can't won't isn't didn't wasn't aren't couldn't wouldn't shouldn't haven't hasn't
I'm I'll I've you're you'll you've we're we'll we've they're they'll that's there's here's
what's who's let's she's he's Sam's Mia's Jo's Ravi's cat's dog's robot's
"""

# Names of people and places, for the capitals lesson. The first letters
# cover both hands, so both Shift keys are used.
NAMES = """
Amir Ava Ben Bella Carlos Chloe Daniel Dina Eli Emma Femi Freya Grace Gus Hana Harry Idris Ivy Jack Jada
Kai Kiran Leah Leo Maya Mia Musa Nadia Noah Olivia Omar Pippa Priya Quinn Rosa Ravi Sam Sofia Tariq Tess
Uma Umar Vera Victor Will Wren Xavier Yasmin Yusuf Zara Zane
London Leeds Cardiff Belfast Glasgow York Bath Dover Exeter Oxford Paris Rome Cairo Lagos Delhi Tokyo Quebec Jaipur Kenya
Iceland Norway Uganda Vienna Warsaw Zambia
Monday Tuesday Wednesday Thursday Friday Saturday Sunday January March April June August October November
"""


def split(text):
    seen, out = set(), []
    for w in text.split():
        if w not in seen:
            seen.add(w)
            out.append(w)
    return out


def everyday():
    return split(EVERYDAY)


def all_words():
    """Every plain word once, the everyday ones first."""
    return split(EVERYDAY + SHORT + LONGER)


def computing():
    return split(COMPUTING)


def doubles():
    return split(DOUBLES)


def apostrophes():
    return split(APOSTROPHES)


def names():
    return split(NAMES)
