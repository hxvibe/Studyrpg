PROP = ("Stylized low-poly game prop, chunky faceted shapes, flat clean colors, matte surface, "
        "subtle glowing accents, one single object, centered, plain background, no text, no letters, no ground plane.")
CHAR = ("Stylized low-poly game character, chunky faceted shapes, flat clean colors, matte surface, "
        "big readable silhouette, neutral pose, one single character, centered, plain background, no text, no ground plane.")

# (이름, 쓰임, 크기, 삼각형, 주의, 종류, 프롬프트)
G = []
def group(code, title, stage, note, items): G.append((code, title, stage, note, items))

group("A", "첫 완성판", "3단계", "가장 먼저 만들 것. 이 10개만 있으면 스테이지 10개를 할 수 있다.", [
("대포 받침", "바닥에 놓는 대포의 아래쪽", "폭 35cm", 1500, "포신과 따로 만든다. 위쪽 가운데에 포신을 끼울 홈이 필요하다.", "P",
 "A sturdy round cannon base made of sandstone and brass, two upright brackets on top to hold a barrel, small clock gears on the sides, short wide feet, orange and gold palette, empty brackets with no barrel attached."),
("대포 포신", "조준 방향에 따라 위아래로 움직이는 부분", "길이 40cm", 1500, "받침 없이 포신만. 회전축이 될 양쪽 돌기가 있어야 한다.", "P",
 "A short fat cannon barrel only, brass with sandstone rings, wide flared muzzle, two round pivot pins on both sides, glowing orange energy ring near the muzzle, lying horizontally, no base and no wheels."),
("꼭짓점 손잡이", "손으로 잡고 끄는 조준점", "지름 8cm", 300, "사방에서 똑같이 보이는 모양이어야 잡기 쉽다.", "P",
 "A small glowing eight-pointed star crystal, symmetrical from every side, bright golden core, pale yellow translucent tips, thick and easy to grab, floating magical control handle."),
("포탄", "대포에서 나가는 공", "지름 10cm", 200, "회전이 보이도록 띠 무늬를 넣는다.", "P",
 "A small round cannonball made of amber glass with a brass band around the middle, a tiny glowing gear inside, smooth faceted sphere, warm orange light."),
("벽 블록", "포물선으로 넘어야 하는 벽. 쌓아서 쓴다.", "가로 50 x 세로 50 x 두께 10cm", 300, "위아래가 평평해야 틈 없이 쌓인다.", "P",
 "A square thin desert stone wall slab, perfectly flat top and bottom for stacking, straight edges, carved line border on the front, a few chipped corners, sandy beige with faint orange glowing cracks."),
("돌 껍질", "멈춤이를 감싼 회색 껍질. 맞히면 깨진다.", "폭 30cm", 800, "속이 빈 달걀 모양. 모든 생물에 크기만 바꿔 다시 쓴다.", "P",
 "A hollow egg-shaped shell made of cracked gray stone plates, jagged gaps between plates, dim cold blue light leaking through the gaps, a frozen clock face pattern carved on the front."),
("모래여우", "첫 멈춤이가 깨어난 모습. 책상에 산다.", "키 25cm", 2000, "굳은 모습은 같은 모델을 코드로 회색 처리하고 돌 껍질을 씌운다.", "C",
 "A tiny cute desert fox with oversized triangular ears, round body, short legs, fluffy tail shaped like a sand wave, warm orange and cream fur, big friendly eyes, a small golden gear on its forehead, standing."),
("틱의 몸", "동료 시계 부엉이", "키 18cm", 1800, "날개 없이 만든다. 눈의 바늘은 코드로 그린다.", "C",
 "A palm-sized round clockwork owl body without wings, two large blank round clock-dial eyes, small brass beak, copper and teal feathers made of metal plates, a wind-up key on its back, tiny feet, slightly proud expression."),
("틱의 날개", "퍼덕이는 날개 한쪽", "길이 12cm", 300, "한쪽만 만들고 반대쪽은 뒤집어 쓴다.", "P",
 "A single small mechanical owl wing, layered teal and copper metal feathers, round brass joint at the shoulder end, slightly spread, left wing only."),
("차원문 틀", "벽에 열리는 다섯 지역의 문", "폭 110 x 높이 200cm", 2100, "가운데가 뚫려 있어야 한다. 빛나는 색만 바꿔 5곳에 쓴다.", "P",
 "A tall arched magic doorway frame, empty open center, broken stone blocks held together by brass clock gears, glowing white seams, a round blank clock dial at the top, flat back so it can sit against a wall, neutral gray stone."),
])

group("B", "좌표 사막 - 무기와 보스", "4단계", "보스는 따로 움직이는 부분이 많아 조각으로 나눈다.", [
("제곱근 방패", "넓이 공격을 막는 정사각형 방패", "한 변 45cm", 500, "정사각형이어야 한다. 숫자와 기호는 코드로 넣는다.", "P",
 "A perfectly square magic shield, thick brass frame, flat translucent amber glass panel in the center, small gears at the four corners, handle on the back, blank front surface."),
("인수분해 검", "식 골렘을 블록으로 나누는 검", "길이 80cm", 800, "손잡이 굵기는 지름 3~4cm로 맞춘다.", "P",
 "A broad sword whose blade is made of stacked glowing square and rectangular crystal blocks, brass crossguard shaped like a ruler, leather-wrapped grip, golden and orange colors, blunt friendly design."),
("식 골렘", "인수분해 검으로 해체하는 연습용 적", "키 70cm", 2000, "가슴은 식을 띄울 수 있게 비워 둔다.", "C",
 "A blocky sandstone golem built from square and rectangular tiles, flat blank chest plate, small round glowing eyes, thick short arms and legs, orange light between the tiles, clumsy and friendly look, standing with arms slightly apart."),
("보스 시계판 몸체", "수호자 '멈춘 시계'의 본체", "지름 150cm", 3000, "바늘, 갑옷, 핵이 없는 몸체만.", "P",
 "A giant round clock guardian body, thick sandstone and brass ring, blank dial face with twelve raised markers, a round empty socket in the center, two heavy stone shoulders on the sides, no clock hands, no armor, desert temple style."),
("보스 시계바늘", "멈춰 있다가 마지막에 도는 바늘", "길이 60cm", 300, "하나만 만들어 크기를 바꿔 긴바늘과 짧은바늘로 쓴다.", "P",
 "A single ornate clock hand, long brass pointer with an arrow tip, round hole at the base for an axle, thin glowing orange line down the middle, flat design."),
("보스 갑옷 조각", "식이 뜨는 갑옷. 여섯 장을 둘러 붙인다.", "폭 50cm", 500, "겉면이 매끈해야 식이 잘 보인다.", "P",
 "A single curved armor plate, smooth blank front surface, dark bronze with golden rim, two broken chain links at the top, slightly bent to fit around a round body."),
("보스 약점 핵", "마지막에 드러나는 약점", "지름 25cm", 500, "", "P",
 "A round glowing clockwork heart, transparent amber crystal sphere with tiny gears inside, brass claws holding it, strong warm light, precious and fragile look."),
("던지는 톱니", "보스가 던지는 넓이 공격", "한 변 35cm", 400, "숫자를 띄울 가운데를 비워 둔다.", "P",
 "A thick square-shaped stone gear, small teeth along all four sides, flat blank center, cracked sandstone with glowing red-orange edges."),
("선인장 고슴도치", "두 번째 깨어난 생물", "키 20cm", 1500, "", "C",
 "A round baby hedgehog whose spines are a green cactus, a pink flower on its head, tiny paws, sleepy smile, soft green and beige colors, sitting."),
("태엽 도마뱀", "세 번째 깨어난 생물. 벽에 붙는다.", "길이 30cm", 1500, "배 쪽을 평평하게 해야 벽에 붙는다.", "C",
 "A small flat lizard with sun-colored scales, curled spiral tail like a clock spring, wide round toes, cheerful eyes, orange and turquoise, seen in a crawling pose, flat belly."),
("사막 바위", "문 주변 장식", "폭 60cm", 400, "돌려 가며 여러 개로 쓴다.", "P",
 "A cluster of three floating desert rocks, geometric shapes like cubes and prisms half carved out of sandstone, warm sunset orange shading, thin glowing grid lines on one side."),
("사막 마을 집", "멈춘 마을의 집. 책상 위 크기.", "폭 30cm", 900, "세 채를 돌려 놓으면 마을이 된다.", "P",
 "A tiny desert village house, rounded clay walls, flat roof with a small clock tower chimney, blue wooden door, warm light in the windows, miniature diorama piece."),
("전리품 벽시계", "보스를 깨면 벽에 걸리는 시계. 실제 시각을 보여 준다.", "지름 30cm", 800, "바늘은 '보스 시계바늘'을 작게 줄여 쓴다.", "P",
 "A small round wall clock trophy, sandstone and brass frame, blank dial with twelve raised markers and no hands, tiny shoulder stones on both sides, flat back for wall mounting."),
])

group("C", "내 방 기지", "5단계", "퀘스트, 강화, 상점, 수집에 쓰는 물건. 방이 좁아 보이지 않게 작게 만든다.", [
("퀘스트 게시판", "오늘의 퀘스트와 지역 선택. 벽에 건다.", "폭 90 x 높이 60cm", 1500, "가운데를 비워 둔다. 퀘스트 글은 코드로 띄운다.", "P",
 "A wide wooden quest board for a wall, empty cork center area, thick timber frame with brass corners, a small tiled roof on top, two hanging lanterns at the sides, a tiny owl perch on the roof, flat back."),
("퀘스트 종이", "게시판에 붙는 종이. 떼면 퀘스트를 받는다.", "폭 14 x 높이 18cm", 150, "색만 바꿔 다섯 과목에 쓴다.", "P",
 "A single blank parchment notice, slightly curled corners, a round wax seal at the bottom, a brass pin at the top, cream colored, completely empty surface."),
("퀘스트 완료 도장", "퀘스트를 끝내면 종이에 직접 찍는 도장", "높이 10cm", 300, "", "P",
 "A chunky hand stamp with a round brass bottom and a wooden handle shaped like a small owl head, warm brown and gold."),
("강화 작업대", "스킬을 강화하는 대장간. 책상 위에 놓는다.", "폭 45cm", 1800, "", "P",
 "A miniature blacksmith workbench, small anvil in the middle, a tiny glowing furnace on the left, tool rack on the right, clockwork gears under the table, dark wood, brass and warm orange fire light."),
("강화 망치", "시간 조각을 두드려 강화하는 망치", "길이 28cm", 400, "손잡이 굵기는 지름 3cm 정도.", "P",
 "A short forging hammer, chunky brass head with a glowing hourglass-shaped gem inside, leather-wrapped wooden handle."),
("시간 조각", "적을 깨우면 나오는 재화", "높이 5cm", 100, "많이 나오므로 아주 가볍게 만든다.", "P",
 "A small sharp crystal shard shaped like a slice of a clock face, translucent pale gold, glowing edges, very simple geometry."),
("시간 조각 병", "모은 조각이 쌓이는 병", "높이 22cm", 600, "속이 비어 있어야 조각이 쌓이는 모습을 넣을 수 있다.", "P",
 "An empty round glass jar with a brass lid shaped like a clock crown, thick clear glass, a thin metal band around the middle, small wooden stand."),
("보물상자 몸통", "보스 보상 상자의 아래쪽", "폭 35cm", 600, "뚜껑과 따로 만들어야 열 수 있다.", "P",
 "The bottom half of a small treasure chest without a lid, open and empty inside, dark wood planks, brass edges, gear-shaped lock plate on the front."),
("보물상자 뚜껑", "열리는 부분", "폭 35cm", 400, "몸통을 만든 뒤 같은 그림을 참고 이미지로 넣는다.", "P",
 "Only the curved lid of a small treasure chest, dark wood planks, brass edges, two hinges at the back, gear-shaped ornament on top, hollow underside."),
("전시 선반", "전리품과 생물을 올려 두는 벽 선반", "폭 80cm", 700, "윗면이 평평해야 한다.", "P",
 "A long wall shelf with a flat empty top, two brass gear-shaped brackets below, light wood, thin glowing line along the front edge, flat back."),
("스킬 받침대", "배운 스킬을 골라 장착하는 곳", "지름 40cm", 900, "위에 스킬 아이콘이 떠 있게 한다.", "P",
 "A low round pedestal with five empty shallow sockets arranged in a ring on top, stone and brass, soft white light coming from each socket, small steps around the base."),
("기록책", "과목별 기록과 틀린 문제를 보는 책", "폭 40cm (펼친 크기)", 600, "양쪽 페이지를 비워 둔다.", "P",
 "A thick open magic book with completely blank cream pages, leather cover with brass corners, five colored ribbon bookmarks, resting open."),
("상점 수레", "상인이 끌고 오는 작은 상점", "폭 60cm", 2000, "진열대는 비워 둔다.", "P",
 "A small two-wheeled merchant cart, striped teal and cream canopy, three empty display shelves, hanging lantern, wheels shaped like clock gears, cozy wooden build."),
("상인 '보따리'", "방 꾸미기 장식을 파는 거북이", "키 45cm", 2500, "", "C",
 "A cheerful old tortoise merchant standing on two legs, a huge patched backpack shaped like his shell, round glasses, green scarf, short wooden cane, moss and tiny flowers on the backpack, kind smile."),
("틱의 둥지", "틱이 쉬는 자리. 저장 지점으로 쓴다.", "폭 25cm", 700, "", "P",
 "A cozy bird nest built from copper wires, watch springs and soft teal feathers, shallow empty center, small brass bell hanging at the side."),
("지역 열쇠", "새 문을 여는 열쇠", "길이 15cm", 400, "보석 색만 바꿔 다섯 지역에 쓴다.", "P",
 "A large old-fashioned brass key, the handle is a round gear with a single faceted white gem in the center, the teeth shaped like clock hands."),
("별 배지", "스테이지 별점 표시", "폭 10cm", 150, "", "P",
 "A chunky five-pointed star badge, polished gold with beveled edges, tiny gear pattern around the rim, simple shape."),
("화난 멈춤이 뿔", "복수전에 나오는 적에게 씌우는 장식", "폭 20cm", 300, "생물 머리에 얹어 쓴다. 적을 새로 만들 필요가 없다.", "P",
 "A pair of small jagged red crystal horns connected by a thin dark headband, glowing cracks, playful rather than scary."),
("조각 등불", "방 장식", "높이 25cm", 500, "", "P",
 "A standing desk lantern, brass cage with a floating glowing crystal shard inside, round handle on top, warm golden light."),
("태엽 화분", "방 장식", "높이 30cm", 600, "", "P",
 "A small potted plant with leaves made of green glass and stems of twisted copper spring, terracotta pot with a blank clock dial on the front."),
("미니 천체 모형", "방 장식", "높이 35cm", 1000, "", "P",
 "A tabletop brass orrery, one glowing yellow sphere in the center, four small colored planets on thin rings, round wooden base."),
])

group("D", "메아리 숲 (영어)", "6단계", "청록과 연두. 소리에 반응해 빛나는 숲.", [
("잎사슴", "숲의 깨어난 생물", "키 30cm", 2000, "", "C",
 "A tiny baby deer with antlers made of glowing green leaves, round fluffy body, teal and lime colors, large gentle eyes, small bell around its neck, standing."),
("메아리 개구리", "숲의 깨어난 생물", "키 15cm", 1200, "", "C",
 "A small chubby frog with a big translucent throat pouch glowing teal, leaf hat on its head, wide smile, sitting."),
("주문 지팡이", "단어를 외칠 때 드는 지팡이", "길이 50cm", 600, "손잡이 굵기는 지름 3cm 정도.", "P",
 "A short magic wand made of twisted living wood, a teal crystal shaped like a sound wave ripple at the tip, small leaves growing on the handle."),
("단어 구슬", "음성 인식이 안 될 때 던지는 단어", "지름 12cm", 200, "겉을 비워 둔다. 단어는 코드로 띄운다.", "P",
 "A smooth glass orb with a faint teal glow, a thin wooden ring around it, blank clear surface, light mist inside."),
("침묵의 나무 몸통", "영어 지역 보스의 본체", "키 180cm", 4000, "팔 가지 없이 만든다.", "C",
 "A huge ancient tree guardian trunk with a solemn sleeping face, mouth covered by a thick band of gray vines, dark teal bark, dim leaves on top, wide roots as feet, no arms and no long branches."),
("침묵의 나무 팔", "주문으로 얼리는 팔 가지", "길이 90cm", 900, "한쪽만 만들어 뒤집어 쓴다.", "P",
 "A single long tree-branch arm with a three-fingered wooden hand, dark teal bark, hanging vines, round joint at the shoulder end."),
("소리 버섯", "말하면 빛나는 장식", "높이 20cm", 400, "", "P",
 "A cluster of three glowing mushrooms, caps shaped like small speaker cones, teal stems, lime green light under the caps."),
("메아리 꽃", "듣기 문제를 들려주는 꽃", "높이 30cm", 500, "", "P",
 "A large flower shaped like an old gramophone horn, teal and white petals, curled leaf stem, soft glow from inside."),
("전리품 속삭이는 잎", "보스를 깨면 벽에 걸리는 액자", "폭 30cm", 500, "", "P",
 "A round wooden wall frame holding one large glowing green leaf behind glass, small vines growing over the frame, flat back."),
])

group("E", "번개 협곡 (과학)", "6단계", "보라와 노랑. 부품을 손으로 잡아 잇는 지역.", [
("번개 다람쥐", "협곡의 깨어난 생물", "키 20cm", 1500, "", "C",
 "A small purple squirrel with a big zigzag-shaped fluffy tail glowing yellow at the tip, short round body, curious face, holding nothing, standing on two legs."),
("구름 양", "협곡의 깨어난 생물", "키 25cm", 1500, "", "C",
 "A round little sheep whose wool is a soft violet storm cloud, tiny yellow sparks in the wool, dark short legs, calm sleepy face, standing."),
("회로 장갑", "전류를 잇는 장갑", "길이 25cm", 900, "속이 비어 있어야 손 위치에 맞춰 씌울 수 있다.", "P",
 "A single chunky protective glove, dark purple leather, copper wires running along the fingers, round yellow power gem on the back of the hand, open cuff, right hand."),
("전지", "회로 부품", "길이 18cm", 300, "양극 쪽이 볼록해야 극을 구별할 수 있다.", "P",
 "A chunky cylindrical battery, one end with a raised metal bump, the other end flat, half copper and half dark purple, blank surface."),
("전구", "회로 부품. 이으면 켜진다.", "높이 15cm", 400, "", "P",
 "A round clear glass light bulb with a simple filament, brass screw base, two metal contact loops at the bottom sides, unlit."),
("저항", "회로 부품", "길이 15cm", 250, "", "P",
 "A chunky electronic resistor component, rounded ceramic body with three plain color bands, thick copper wire ends on both sides."),
("스위치", "회로 부품. 손으로 올리고 내린다.", "폭 15cm", 400, "레버가 세워진 상태로 만든다.", "P",
 "A retro knife switch, upright copper lever with a round wooden handle, small stone base, two brass contacts."),
("회로 거인 몸통", "과학 지역 보스의 본체", "키 190cm", 4000, "팔과 심장 없이 만든다.", "C",
 "A towering rock giant body without arms, dark purple stone with broken copper circuit lines across the surface, an empty round socket in the chest, small dark eye lamps, heavy legs, powered-off look."),
("회로 거인 팔", "회로를 이으면 움직이는 팔", "길이 110cm", 1200, "한쪽만 만들어 뒤집어 쓴다.", "P",
 "A single massive rock arm with a big fist, dark purple stone, broken copper lines along it, round metal joint at the shoulder end."),
("회로 거인 심장", "마지막에 켜는 심장", "지름 25cm", 500, "", "P",
 "A round power core, yellow crystal in a copper coil cage, four connector plugs around the edge, electric sparks feeling."),
("햇빛 씨앗", "빛의 정원. 빛과 물을 주면 자란다.", "높이 12cm", 300, "", "P",
 "A large plump seed with a tiny sprout on top, two small green leaves, golden glowing stripes on the shell."),
("자란 햇빛 나무", "빛의 정원. 다 자란 모습.", "높이 60cm", 1200, "", "P",
 "A small magical tree with broad flat leaves that look like solar panels, glowing green veins, golden fruit, curved trunk."),
("생명의 펌프", "생명의 강. 순환을 돌리는 장치.", "높이 35cm", 900, "진짜 장기처럼 보이지 않게 한다.", "P",
 "A friendly fantasy water pump shaped like a rounded red crystal with four glass pipes coming out, two pipes blue and two pipes red, brass valves, clean and non-realistic."),
("별 망원경", "별의 전망대", "높이 70cm", 1200, "접안부가 눈높이에 오도록 코드로 높이를 맞춘다.", "P",
 "A brass telescope on a wooden tripod, purple lens glass, star-shaped focus knob, slightly tilted upward."),
("전리품 번개 병", "보스를 깨면 선반에 놓인다", "높이 22cm", 500, "", "P",
 "A corked glass bottle with a small yellow lightning bolt floating inside, copper wire wrapped around the neck, dark purple wooden stand."),
])

group("F", "모래시계 유적 (역사)", "6단계", "갈색과 청동색. 실제 유물을 그대로 본뜨지 않은 판타지 유물.", [
("흙인형 망아지", "유적의 깨어난 생물", "키 25cm", 1500, "", "C",
 "A small pony made of warm terracotta clay, simple carved saddle pattern, short sturdy legs, tiny cracks filled with gold, friendly eyes, standing."),
("청동 거북", "유적의 깨어난 생물", "폭 25cm", 1500, "", "C",
 "A small turtle with an aged bronze shell decorated with raised spiral patterns, green patina, slow gentle expression, walking pose."),
("시간의 모래시계", "사건을 이으면 적이 느려지는 도구", "높이 25cm", 700, "", "P",
 "A handheld hourglass with a bronze frame, glowing golden sand floating in the middle, grip handle on the side, ancient fantasy ornaments."),
("사건 석판", "순서대로 이을 사건 조각", "폭 25 x 높이 18cm", 250, "앞면을 비워 둔다. 사건 이름은 코드로 띄운다.", "P",
 "A flat stone tablet with a smooth blank front, carved border, puzzle-like connector notch on the left and right sides, brown stone with bronze edges."),
("뒤섞인 왕 몸체", "역사 지역 보스의 본체", "키 180cm", 4000, "왕관 없이 만든다. 특정 나라나 실제 왕처럼 보이지 않게 한다.", "C",
 "A tall fantasy stone king statue guardian, robe assembled from mismatched patterned stone pieces of different colors, calm masked face, bare head without a crown, hands resting on a broken stone staff, not based on any real country."),
("왕관 조각", "바로 이으면 맞춰지는 왕관. 다섯 조각.", "폭 15cm", 250, "하나만 만들어 다섯 번 돌려 쓴다.", "P",
 "A single curved segment of a bronze crown, one pointed tip with a round amber gem, clean broken edges on both sides, one fifth of a full ring."),
("떠 있는 유적 탑", "문 주변 장식", "높이 50cm", 1000, "", "P",
 "A small floating ruined stone tower, broken in the middle with the upper half hovering above the lower half, bronze bands, dust and golden light between the pieces."),
("시대의 종", "순서를 다 맞추면 울리는 종", "높이 35cm", 600, "", "P",
 "A hanging bronze bell on a simple wooden frame, swirling cloud patterns, green patina, blank smooth band around the middle."),
("전리품 청동 왕관", "보스를 깨면 선반에 놓인다", "폭 22cm", 600, "", "P",
 "A complete small bronze crown with five pointed tips and five round amber gems, resting on a dark red cushion."),
])

group("G", "거울 도서관 (국어)", "6단계", "남색과 은색. 혼자 떠드는 책들.", [
("책나방", "도서관의 깨어난 생물", "폭 25cm", 1200, "", "C",
 "A cute fluffy moth whose wings are open book pages, silver and navy colors, round body, feathery antennae shaped like quill pens, wings spread."),
("잉크 고양이", "도서관의 깨어난 생물", "키 22cm", 1500, "", "C",
 "A small kitten made of glossy dark blue ink, dripping tail tip, silver glowing eyes, round cheeks, sitting politely."),
("진실의 검", "근거가 틀린 문장을 베는 검", "길이 75cm", 700, "손잡이 굵기는 지름 3~4cm로 맞춘다.", "P",
 "A slim silver sword with a mirror-like blade, crossguard shaped like an open book, navy leather grip, a quill feather ornament at the pommel, blunt friendly design."),
("문장 판", "날아오는 문장. 베는 대상.", "폭 60 x 높이 12cm", 150, "앞면을 비워 둔다. 문장은 코드로 띄운다.", "P",
 "A long thin horizontal glass plate with a silver frame, blank dark blue surface, small paper tags at both ends."),
("날아다니는 책", "떠드는 일반 적", "폭 30cm", 600, "", "C",
 "A flying hardcover book with a mischievous face on its cover, pages flapping like wings, small silver fangs made of bookmarks, navy cover, playful."),
("거짓말하는 책", "국어 지역 보스", "폭 150cm (펼친 크기)", 4500, "양쪽 페이지를 비워 둔다.", "C",
 "A gigantic open grimoire boss floating upright, two blank pages like a wide chest, a sly smiling mask in the center of the spine, long paper ribbon arms, silver chains, navy leather cover with cracked mirrors on it."),
("거울 책장", "문 주변 장식. 구한 책이 꽂힌다.", "폭 60 x 높이 90cm", 1200, "칸을 비워 둔다.", "P",
 "A tall narrow bookshelf with empty shelves, silver frame, mirror panels on the back, navy wood, small crescent ornament at the top, flat back."),
("깃펜", "빈칸을 채울 때 쓰는 도구", "길이 25cm", 300, "", "P",
 "A large magical quill pen, silver and navy feather, glowing blue nib, comfortable thick grip."),
("전리품 거울 책갈피", "보스를 깨면 벽에 걸린다", "높이 30cm", 400, "", "P",
 "A large ornamental bookmark made of silver with a small oval mirror at the top, navy tassel at the bottom, flat back for wall mounting."),
])

group("H", "최종장 - 시계탑", "마지막", "다섯 지역을 다 만든 뒤에 만든다.", [
("크로노", "최종 상대. 안쓰러운 어른에 가깝다.", "키 170cm", 5000, "무섭게 만들지 않는다. 팔다리를 움직이려면 리깅이 필요하다.", "C",
 "A tall thin elderly clockmaker, long gray coat with stopped pocket watches hanging from it, silver hair, tired gentle face, one cracked round monocle, gloves, quiet and sad look, standing straight in A-pose with empty hands."),
("크로노의 지팡이", "시간을 멈추는 지팡이", "길이 120cm", 700, "", "P",
 "A tall dark metal staff, the top is a large clock ring with no hands, gray frozen crystal in the middle, simple elegant shape."),
("시계탑", "방 가운데 솟는 미니어처 탑", "높이 120cm", 5000, "꼭대기 시계판에 바늘을 붙이지 않는다.", "P",
 "A magnificent fantasy clock tower miniature, five sections from bottom to top colored orange, teal, purple, bronze and navy, visible gears through open arches, large blank dial without hands at the top, pointed roof."),
("거대 톱니", "마지막 문제를 풀면 한 칸 돈다", "지름 80cm", 800, "가운데에 축 구멍이 필요하다.", "P",
 "A huge ancient brass gear, twelve thick teeth, round hole in the center, five empty gem sockets around the ring, worn golden surface."),
("시계탑 초침", "틱의 본래 모습", "길이 50cm", 300, "", "P",
 "A slim elegant clock second hand, teal and copper metal, a tiny owl feather engraving near the tip, round axle hole at the base, gentle inner glow."),
])

OUT = __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"..","docs","다섯개의문_모델_프롬프트.txt")
total = sum(len(g[4]) for g in G)
L = []
w = L.append
bar = "=" * 64
w("다섯 개의 문 (가제)\n클로드용 3D 모델 프롬프트 모음\n")
w(f"모델 파일 총 {total}개. 움직이는 부분은 따로 만들도록 나눠서 세었다.\n")
w(bar + "\n사용법\n" + bar)
w("""
1) A 묶음 10개는 이미 만들었다. (다섯개의문_모델_A묶음.zip)
   발사 시험(1단계)이 재미있는지 확인한 뒤 B 묶음으로 넘어간다.

2) 클로드는 블렌더 코드로 모델을 만든다.
   블렌더가 연결된 대화에서 이렇게 한다.
     가) A묶음_미리보기.png와 build_a.py를 첨부한다. 스타일 기준이 된다.
     나) 아래 '공통 지시문'을 먼저 붙여 넣는다.
     다) 만들 모델의 프롬프트를 크기, 삼각형 수와 함께 붙여 넣는다.
   한 번에 3~5개씩 맡기고, 결과를 본 뒤 다음으로 넘어간다.

3) 공통 지시문 (그대로 복사)

   첨부한 그림과 build_a.py의 스타일에 맞춰 블렌더에서 로우폴리 모델을 만들어 줘.
   - build_a.py의 색 이름과 부품 함수를 그대로 쓰고, 필요한 색만 추가해.
   - 플랫 셰이딩, 텍스처 없음. 색은 재질로 구분하고 모델 하나에 8개까지.
   - 1단위는 1m. 앞면은 -Y, 위는 +Z. 적힌 크기와 삼각형 수를 지켜.
   - 바닥에 놓는 물건은 원점을 바닥 가운데에, 움직이는 부품은 회전축에 둬.
   - 글자와 숫자는 넣지 말고, 글을 띄울 면은 평평하게 비워 둬.
   - 내 장면은 지우지 말고 새 장면에 만들어.
   - 앞과 뒤를 그림으로 뽑아 확인하고, 떠 있거나 파묻힌 부품을 고쳐.
   - 모델마다 GLB 파일 하나로 내보내고 삼각형 수와 크기를 알려 줘.

4) 다른 3D 생성 AI를 쓸 때도 '프롬프트' 아래의 영어를 그대로 쓸 수 있다.
   원하지 않는 것을 적는 칸(negative prompt)에는 이 문장을 넣는다.
   realistic, photorealistic, text, letters, numbers, logo, watermark,
   extra limbs, thin fragile parts, multiple objects, background scene

5) 결과 검사
   [ ] 크기와 앞쪽 방향이 맞는가
   [ ] 움직일 부분이 붙어 있지 않은가
   [ ] 글자를 띄울 면이 비어 있는가
   [ ] 1m 떨어져서도 무엇인지 알아볼 수 있는가
""")
w(bar + "\n묶음 안내\n" + bar + "\n")
for c, t, s, n, it in G:
    w(f"  {c}. {t:<18}  {len(it):>2}개  {s}")
w("")
longest = 0
for c, t, s, n, it in G:
    w("\n" + bar + f"\n{c}. {t}  ({s}, {len(it)}개)\n" + bar + f"\n{n}\n")
    for i, (name, use, size, tri, warn, kind, p) in enumerate(it, 1):
        full = p + " " + (PROP if kind == "P" else CHAR)
        longest = max(longest, len(full))
        w(f"[{c}{i:02d}] {name}")
        w(f"  쓰임      {use}")
        w(f"  크기      {size}")
        w(f"  삼각형    {tri:,}개 이하")
        if warn: w(f"  주의      {warn}")
        w("  프롬프트")
        w(full + "\n")
w("\n" + bar + "\n모델을 만들지 않아도 되는 것 (코드로 그림)\n" + bar)
w("""
  좌표판, 포물선 궤적, 식과 숫자, 고리, 가시 천장, 인수분해 블록,
  벽 균열, 문 안쪽의 빛, 폭발과 반짝임, 전선과 전류, 안개와 모래,
  메뉴 버튼, 체력과 별점 표시, 생물의 굳은 모습(회색 처리)
""")
open(OUT, "w", encoding="utf-8").write("\n".join(L))
names = [i[0] for g in G for i in g[4]]
print("total", total, "unique", len(set(names)), "longest prompt", longest)
print([(g[0], len(g[4]), sum(i[3] for i in g[4])) for g in G])
