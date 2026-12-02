// Schematic positions are independent of geographic station coordinates.
const lines={1:{name:'Yonge–University',color:'#f0c020'},2:{name:'Bloor–Danforth',color:'#009949'},4:{name:'Sheppard',color:'#b01068'},5:{name:'Eglinton',color:'#e7792b'},6:{name:'Finch West',color:'#8c8c8c'}};
const stations=[];const routes={};
function route(line,items){routes[line]=items.map(([name,x,y,lat,lon])=>{let s=stations.find(s=>s.name===name);if(s){s.lines.push(line);return s} s={id:name.toLowerCase().replace(/[^a-z0-9]+/g,'-'),name,x,y,lat,lon,lines:[line]};stations.push(s);return s});}
route(1,[
['Vaughan Metropolitan Centre',368,330,43.794,-79.527],
['Highway 407',368,378,43.784,-79.523],
['Pioneer Village',415,428,43.777,-79.510],
['York University',461,478,43.774,-79.499],
['Finch West',508,528,43.765,-79.491],
['Downsview Park',546,569,43.754,-79.478],
['Sheppard West',584,610,43.750,-79.462],
['Wilson',584,654,43.734,-79.450],
['Yorkdale',584,688,43.725,-79.448],
['Lawrence West',584,722,43.716,-79.444],
['Glencairn',584,756,43.709,-79.441],
['Cedarvale',584,784,43.699,-79.435],
['St Clair West',636,842,43.684,-79.415],
['Dupont',689,932,43.675,-79.407],
['Spadina',689,961,43.667,-79.404],
['St George',736,961,43.668,-79.399],
['Museum',736,1027,43.667,-79.394],
['Queen’s Park',736,1089,43.660,-79.390],
['St Patrick',736,1150,43.655,-79.389],
['Osgoode',736,1211,43.651,-79.386],
['St Andrew',736,1271,43.647,-79.384],
['Union',782.5,1346.5,43.6453,-79.3806],
['King',829,1271,43.649,-79.378],
['Queen',829,1211,43.652,-79.379],
['TMU',829,1150,43.656,-79.380],
['College',829,1089,43.661,-79.383],
['Wellesley',829,1027,43.665,-79.384],
['Bloor–Yonge',829,961,43.671,-79.386],
['Rosedale',829,927,43.676,-79.389],
['Summerhill',829,893,43.682,-79.391],
['St Clair',829,859,43.688,-79.394],
['Davisville',829,825,43.698,-79.397],
['Eglinton',829,784,43.707,-79.398],
['Lawrence',829,722,43.725,-79.402],
['York Mills',829,654,43.745,-79.406],
['Sheppard–Yonge',829,616,43.762,-79.411],
['North York Centre',829,567,43.769,-79.413],
['Finch',829,496,43.781,-79.415]
]);
route(2,[
['Kipling',177,961,43.638,-79.536],['Islington',212,961,43.645,-79.524],['Royal York',247,961,43.649,-79.511],['Old Mill',283,961,43.651,-79.495],['Jane',317,961,43.650,-79.484],['Runnymede',353,961,43.652,-79.475],['High Park',388,961,43.654,-79.466],['Keele',423,961,43.656,-79.460],['Dundas West',458,961,43.657,-79.453],['Lansdowne',493,961,43.660,-79.442],['Dufferin',528,961,43.661,-79.435],['Ossington',564,961,43.662,-79.426],['Christie',598,961,43.664,-79.418],['Bathurst',633,961,43.666,-79.411],['Spadina',689,961],['St George',736,961],['Bay',782,961,43.670,-79.390],['Bloor–Yonge',829,961],
['Sherbourne',884,961,43.672,-79.376],['Castle Frank',919,961,43.674,-79.369],['Broadview',954,961,43.677,-79.359],['Chester',989,961,43.679,-79.352],['Pape',1024,961,43.680,-79.345],['Donlands',1060,961,43.681,-79.338],['Greenwood',1095,961,43.683,-79.330],['Coxwell',1130,961,43.684,-79.323],['Woodbine',1165,961,43.687,-79.313],['Main Street',1200,961,43.690,-79.302],['Victoria Park',1259,902,43.695,-79.289],['Warden',1317,843,43.712,-79.279],['Kennedy',1376,784,43.732,-79.264]
]);
route(4,[['Sheppard–Yonge',829,616],['Bayview',891,616,43.766,-79.386],['Bessarion',953,616,43.769,-79.376],['Leslie',1015,616,43.771,-79.366],['Don Mills',1078,616,43.775,-79.346]]);
route(5,[
['Mount Dennis',364,784,43.689,-79.488],['Keelesdale',405,784,43.691,-79.475],['Caledonia',446,784,43.693,-79.465],['Fairbank',487,784,43.696,-79.450],['Oakwood',528,784,43.697,-79.442],['Cedarvale',584,784],['Forest Hill',649,784,43.701,-79.426],['Chaplin',706,784,43.704,-79.417],['Avenue',763,784,43.705,-79.406],['Eglinton',829,784],
['Mount Pleasant',884,784,43.708,-79.390],['Leaside',919,784,43.711,-79.367],['Laird',954,784,43.713,-79.360],['Sunnybrook Park',990,784,43.718,-79.349],['Don Valley',1025,784,43.721,-79.338],['Aga Khan Park & Museum',1060,784,43.725,-79.332],['Wynford',1095,784,43.727,-79.324],['Sloane',1130,784,43.725,-79.315],['O’Connor',1165,784,43.728,-79.303],['Pharmacy',1201,784,43.730,-79.288],['Hakimi Lebovic',1236,784,43.731,-79.282],['Golden Mile',1271,784,43.732,-79.277],['Birchmount',1306,784,43.733,-79.272],['Ionview',1341,784,43.734,-79.268],['Kennedy',1376,784]
]);
route(6,[
['Humber College',111,528,43.729,-79.606],['Westmore',136,528,43.735,-79.600],['Martin Grove',159,528,43.738,-79.595],['Albion',182,528,43.741,-79.588],['Stevenson',207,528,43.744,-79.582],['Mount Olive',230,528,43.746,-79.578],['Rowntree Mills',253,528,43.748,-79.572],['Pearldale',278,528,43.750,-79.565],['Duncanwoods',300,528,43.752,-79.557],['Milvan Rumike',325,528,43.754,-79.551],['Emery',349,528,43.755,-79.543],['Signet Arrow',371,528,43.757,-79.537],['Norfinch Oakdale',396,528,43.758,-79.528],['Jane Finch',420,528,43.760,-79.519],['Driftwood',442,528,43.762,-79.513],['Tobermory',467,528,43.763,-79.504],['Sentinel',491,528,43.764,-79.497],['Finch West',508,528]
]);
const lineNumbers=[
{n:1,x:368,y:292},{n:1,x:829,y:458},
{n:6,x:72,y:528},{n:6,x:548,y:508},
{n:4,x:786,y:616},{n:4,x:1122,y:616},
{n:5,x:322,y:784},{n:5,x:1422,y:784},
{n:2,x:138,y:961},{n:2,x:1466,y:784}
];
const places=[];
function place(name,cat,lat,lon,desc,url,free=false,image=''){places.push({id:name.toLowerCase().replace(/[^a-z0-9]+/g,'-'),name,cat,lat,lon,desc,url,free,image});}
place('Royal Ontario Museum','Culture',43.6677,-79.3948,'A world of dinosaurs, art, and extraordinary architecture.','https://www.rom.on.ca',false,'https://a.travel-assets.com/findyours-php/viewfinder/images/res60/49000/49248-Royal-Ontario-Museum.jpg');
place('Gardiner Museum','Culture',43.6682,-79.3934,'Small objects. Big stories. Discover a world made of clay.','https://www.gardinermuseum.on.ca',false,'https://media.cntraveler.com/photos/67630f1f5a2abf31770be3de/1%3A1/w_640%2Ch_640%2Cc_limit/Gardiner%20Museum%20-%20Photo%3A%20Tom%20Arban%20%281%29.jpg');
place('Philosopher’s Walk','Outdoors',43.667,-79.396,'A leafy little escape between the museum and the university.','https://www.utoronto.ca',true);
place('Queen’s Park','Outdoors',43.6643,-79.3923,'Tree-lined paths and a quiet pause in the middle of the city.','https://www.toronto.ca/explore-enjoy/parks-recreation/',true);
place('Bata Shoe Museum','Culture',43.6673,-79.4002,'See history through a different lens: the shoes we wear.','https://batashoemuseum.ca');
place('Yorkville Village','Shopping',43.6706,-79.3936,'Browse boutiques and wander Yorkville’s tucked-away streets.','https://www.bloor-yorkville.com',true);
place('Koerner Hall','Entertainment',43.668,-79.3965,'An intimate setting for an evening of live music.','https://www.rcmusic.com/performance');
place('Eataly Yorkville','Food & drink',43.6696,-79.3883,'Italian counters, coffee, and plenty of lunch possibilities.','https://www.eataly.ca');
place('Art Gallery of Ontario','Culture',43.6536,-79.3925,'Art across centuries inside a landmark of Toronto architecture.','https://ago.ca');
place('Textile Museum of Canada','Culture',43.6544,-79.386,'Discover art and stories woven into cloth.','https://textilemuseum.ca');
place('Nathan Phillips Square','Landmarks',43.6525,-79.3832,'Meet the Toronto sign and the city’s striking City Hall.','https://www.toronto.ca',true);
place('Toronto Eaton Centre','Shopping',43.6544,-79.3807,'A glass-roofed downtown shopping destination.','https://shops.cadillacfairview.com/property/cf-toronto-eaton-centre',true);
place('St. Lawrence Market','Food & drink',43.6487,-79.3715,'Taste your way through Toronto’s historic market.','https://www.stlawrencemarket.com',true);
place('CN Tower','Landmarks',43.6426,-79.3871,'A Toronto classic with a whole new perspective on the city.','https://www.cntower.ca');
place('Ripley’s Aquarium of Canada','Entertainment',43.6424,-79.386,'An underwater wander, right beside the CN Tower.','https://www.ripleyaquariums.com/canada/');
place('Hockey Hall of Fame','Culture',43.647,-79.377,'Get to know the game and its most treasured trophy.','https://www.hhof.com');
place('Harbourfront Centre','Culture',43.6389,-79.383,'Waterfront arts, public spaces, and room to wander.','https://harbourfrontcentre.com',true);
place('The Power Plant','Culture',43.6385,-79.3823,'Contemporary art in a former waterfront powerhouse.','https://www.thepowerplant.org',true);
place('Scotiabank Arena','Entertainment',43.6435,-79.3791,'Catch a game or see who’s playing on Toronto’s big stage.','https://www.scotiabankarena.com');
place('Toronto Railway Museum','Culture',43.6406,-79.3864,'Explore the city’s railway story at the historic roundhouse.','https://torontorailwaymuseum.com');
place('Rogers Centre','Entertainment',43.6414,-79.3894,'A ballgame and a skyline view in the heart of downtown.','https://www.mlb.com/bluejays/ballpark');
place('Royal Alexandra Theatre','Entertainment',43.6472,-79.3875,'Make a night of it in the Entertainment District.','https://www.mirvish.com');
place('TIFF Lightbox','Culture',43.6466,-79.3903,'Find your next favourite film in Toronto’s cinema hub.','https://tiff.net');
place('Kensington Market','Food & drink',43.6548,-79.4011,'Independent shops, global flavours, and colourful streets.','https://www.destinationtoronto.com/neighbourhoods/westside/kensington-market/',true);
place('Chinatown','Food & drink',43.6529,-79.398,'Follow Spadina for bakeries, dumplings, and lively storefronts.','https://www.destinationtoronto.com',true);
place('Allan Gardens','Outdoors',43.6617,-79.3747,'A green downtown retreat with historic glasshouses.','https://www.toronto.ca/explore-enjoy/parks-recreation/',true);
place('Distillery Historic District','Landmarks',43.6503,-79.3596,'Cobblestone lanes, public art, and restored industrial buildings.','https://www.thedistillerydistrict.com',true);
place('Massey Hall','Entertainment',43.654,-79.3788,'A storied stage for a memorable Toronto night.','https://masseyhall.mhrth.com');
place('Casa Loma','Landmarks',43.678,-79.4094,'A hilltop castle with grand rooms and garden views.','https://casaloma.ca');
place('Spadina Museum','Culture',43.6788,-79.4089,'Step into a historic home above the city.','https://www.toronto.ca/explore-enjoy/history-art-culture/museums/spadina-museum/',true);
place('Christie Pits Park','Outdoors',43.6653,-79.4203,'A neighbourhood park made for a picnic and people watching.','https://www.toronto.ca',true);
place('High Park','Outdoors',43.649,-79.463,'Woodland paths, gardens, and one very good reason to slow down.','https://www.toronto.ca/explore-enjoy/parks-recreation/places-spaces/high-park/',true);
place('Museum of Contemporary Art','Culture',43.654,-79.445,'New perspectives in a former industrial landmark.','https://moca.ca');
place('Evergreen Brick Works','Outdoors',43.684,-79.365,'Ravine trails and heritage buildings in a greener Toronto.','https://www.evergreen.ca/evergreen-brick-works/',true);
place('Danforth Music Hall','Entertainment',43.6763,-79.3567,'Find live music in the heart of the Danforth.','https://www.thedanforth.com');
place('Withrow Park','Outdoors',43.6747,-79.348,'Take a breather in a much-loved east-end park.','https://www.toronto.ca',true);
place('Riverdale Park East','Outdoors',43.6708,-79.355,'An open hillside and a postcard-worthy skyline.','https://www.toronto.ca',true);
place('Aga Khan Museum','Culture',43.7255,-79.3322,'Art and architecture in a peaceful park setting.','https://agakhanmuseum.org');
place('Gibson House Museum','Culture',43.769,-79.4145,'Discover a historic farmhouse surrounded by modern North York.','https://www.toronto.ca',true);
place('Meridian Arts Centre','Entertainment',43.7662,-79.4145,'Theatre, music, and performances in North York.','https://tolive.com');
place('Toronto Botanical Garden','Outdoors',43.7335,-79.3595,'Explore themed gardens and a quieter side of the city.','https://torontobotanicalgarden.ca',true);
place('Downsview Park','Outdoors',43.742,-79.480,'Wide-open green space with trails and room to roam.','https://downsviewpark.ca',true);
place('Black Creek Pioneer Village','Culture',43.7734,-79.5167,'Historic buildings and stories from a different Toronto.','https://blackcreek.ca');
place('Humber Arboretum','Outdoors',43.7333,-79.6073,'Gardens and woodland trails beside Humber College.','https://humber.ca/arboretum/',true);
place('Yorkdale Shopping Centre','Shopping',43.7265,-79.452,'Browse a major shopping destination on the north end of Line 1.','https://yorkdale.com',true);
place('Fairview Mall','Shopping',43.777,-79.344,'A shopping stop right beside Don Mills station.','https://shops.cadillacfairview.com/property/cf-fairview-mall',true);
place('Dufferin Grove Park','Outdoors',43.655,-79.435,'A neighbourhood green space just south of Bloor.','https://www.toronto.ca',true);
const categories=['Culture','Food & drink','Outdoors','Landmarks','Shopping','Entertainment'];
const haversine=(a,b)=>{const r=Math.PI/180,dlat=(b.lat-a.lat)*r,dlon=(b.lon-a.lon)*r;return 6371000*2*Math.asin(Math.sqrt(Math.sin(dlat/2)**2+Math.cos(a.lat*r)*Math.cos(b.lat*r)*Math.sin(dlon/2)**2))};
