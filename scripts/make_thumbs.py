"""허브 카드용 게임 썸네일 SVG 생성 (320x180).
사용: python scripts/make_thumbs.py .   (저장소 루트를 주면 각 게임 폴더에 thumb.svg를 쓴다)
새 게임을 추가하면 T["폴더이름"] = svg(...) 항목을 추가하고 다시 실행한다."""
import sys, os, math, random, re

ROOT = sys.argv[1]
INK = '#1d2433'
S = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'


def dedupe(x):
    def fix(m):
        tag = m.group(0)
        ws = re.findall(r' stroke-width="[^"]*"', tag)
        if len(ws) > 1:
            for w in ws[:-1]:
                tag = tag.replace(w, '', 1)
        return tag
    return re.sub(r'<[^<>]+>', fix, x)


def svg(body, bg):
    return dedupe(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 180" width="320" height="180">'
            f'<defs><clipPath id="r"><rect width="320" height="180" rx="14"/></clipPath></defs>'
            f'<g clip-path="url(#r)">{bg}{body}</g></svg>')


def grad(id_, c1, c2, vertical=True):
    xy = 'x1="0" y1="0" x2="0" y2="1"' if vertical else 'x1="0" y1="0" x2="1" y2="0"'
    return f'<linearGradient id="{id_}" {xy}><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def bgrad(c1, c2):
    return f'<defs>{grad("bg", c1, c2)}</defs><rect width="320" height="180" fill="url(#bg)"/>'


T = {}

# 1. photo puzzle — 풍경 사진을 3x3 조각으로, 한 칸 비고 한 조각이 미끄러지는 중
pic = ('<rect x="70" y="20" width="180" height="140" fill="#8fd3ff"/>'
       '<circle cx="210" cy="55" r="18" fill="#ffd54a"/>'
       '<path d="M70 130 L120 70 L160 115 L190 85 L250 140 L250 160 L70 160Z" fill="#4caf6a"/>'
       '<path d="M120 70 L108 85 L132 85Z" fill="#fff"/>'
       '<rect x="70" y="140" width="180" height="20" fill="#3d8f55"/>')
tiles = ''
for r in range(3):
    for c in range(3):
        if (r, c) == (2, 2):
            continue
        x, y = 70 + c * 60, 20 + r * 46.67
        dx = -14 if (r, c) == (2, 1) else 0
        tiles += (f'<g transform="translate({dx},0)"><svg x="{x}" y="{y}" width="60" height="46.67" viewBox="{x} {y} 60 46.67">{pic}</svg>'
                  f'<rect x="{x}" y="{y}" width="60" height="46.67" fill="none" stroke="#fff" stroke-width="3"/></g>')
T['photo_puzzle'] = svg(
    f'<rect x="64" y="14" width="192" height="152" rx="8" fill="#2b3550"/>'
    f'<rect x="190" y="113" width="60" height="47" fill="#1b2236"/>' + tiles +
    f'<path d="M222 136 h18 m-8 -8 l8 8 l-8 8" fill="none" stroke="#ffd54a" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    f'<rect x="64" y="14" width="192" height="152" rx="8" fill="none" {S}/>',
    bgrad('#ffe7c2', '#ffc7a0'))

# 2. castle siege — 벽돌 성과 날아가는 대포알, 떨어지는 벽돌
bricks = ''
for row in range(6):
    for col in range(7):
        off = 8 if row % 2 else 0
        x = 160 + col * 18 + off
        if x > 272:
            continue
        bricks += f'<rect x="{x}" y="{150 - row * 12}" width="17" height="11" fill="#b6b0a6" stroke="#7d776d" stroke-width="1.5"/>'
T['castle_siege'] = svg(
    '<circle cx="270" cy="30" r="14" fill="#fff3b0"/>'
    '<rect x="0" y="160" width="320" height="20" fill="#6fae4f"/>'
    + bricks +
    f'<rect x="150" y="62" width="30" height="100" fill="#c9c3b8" {S}/><rect x="260" y="62" width="30" height="100" fill="#c9c3b8" {S}/>'
    f'<path d="M150 62 v-10 h8 v6 h7 v-6 h8 v6 h7 v-6 v10" fill="#c9c3b8" {S}/>'
    f'<path d="M260 62 v-10 h8 v6 h7 v-6 h8 v6 h7 v-6 v10" fill="#c9c3b8" {S}/>'
    f'<path d="M275 52 v-22 l18 7 l-18 7" fill="#e5533d" {S}/>'
    f'<path d="M208 162 v-28 a12 12 0 0 1 24 0 v28" fill="#5b3a29" {S}/>'
    '<path d="M40 120 Q 90 40 150 80" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="6 7" opacity=".9"/>'
    f'<circle cx="150" cy="82" r="11" fill="#333" {S}/>'
    f'<rect x="132" y="96" width="14" height="9" fill="#b6b0a6" transform="rotate(-25 139 100)" {S}/>'
    f'<rect x="128" y="118" width="12" height="8" fill="#b6b0a6" transform="rotate(20 134 122)" {S}/>'
    f'<path d="M20 160 l20 -40 l16 40" fill="#8a5a3b" {S}/><circle cx="40" cy="120" r="7" fill="#555" {S}/>',
    bgrad('#9fd8ff', '#e6f6ff'))

# 3. wonder world — 플랫폼 액션: 주인공이 슬라임을 쏨, 동전
ground = ''.join(f'<rect x="{x}" y="150" width="32" height="30" fill="#c97b3d" stroke="{INK}" stroke-width="2"/>' for x in range(0, 320, 32))
T['wonder_world'] = svg(
    '<circle cx="60" cy="40" r="20" fill="#fff6c9" opacity=".9"/>'
    '<path d="M0 120 Q60 80 120 115 T 240 105 T 320 110 V150 H0Z" fill="#6c4fb8" opacity=".55"/>'
    + ground +
    '<rect x="0" y="146" width="320" height="8" fill="#5fc25f"/>'
    f'<rect x="170" y="92" width="96" height="16" rx="4" fill="#5fc25f" {S}/>'
    + ''.join(f'<circle cx="{x}" cy="76" r="7" fill="#ffd54a" {S}/>' for x in (190, 214, 238)) +
    # 주인공
    f'<rect x="66" y="108" width="26" height="30" rx="6" fill="#3b7ddd" {S}/>'
    f'<circle cx="79" cy="98" r="13" fill="#ffd9b0" {S}/><path d="M66 94 q13 -18 26 0" fill="#e5533d" {S}/>'
    f'<circle cx="84" cy="98" r="2.5" fill="{INK}"/>'
    f'<rect x="90" y="114" width="20" height="7" rx="2" fill="#666" {S}/>'
    f'<rect x="70" y="138" width="8" height="10" fill="{INK}"/><rect x="82" y="138" width="8" height="10" fill="{INK}"/>'
    # 총알과 슬라임
    '<path d="M118 117 h40" stroke="#ffe066" stroke-width="5" stroke-linecap="round"/><circle cx="162" cy="117" r="5" fill="#fff59d"/>'
    f'<path d="M200 146 q0 -30 24 -30 q24 0 24 30Z" fill="#7bd35a" {S}/>'
    f'<circle cx="215" cy="128" r="3" fill="{INK}"/><circle cx="232" cy="128" r="3" fill="{INK}"/>',
    bgrad('#2b2d6e', '#d66ba0'))

# 4. crazy bugs — 가운데로 몰려오는 벌레 떼와 조준점
rnd = random.Random(3)
bugs = ''
for i in range(16):
    a = i / 16 * math.tau + rnd.random() * 0.3
    d = 70 + rnd.random() * 60
    x, y = 160 + math.cos(a) * d * 1.3, 90 + math.sin(a) * d * 0.75
    rot = math.degrees(a) + 90 + 180
    col = rnd.choice(['#e5533d', '#7bd35a', '#ffb43b', '#b06ad9'])
    bugs += (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f})">'
             f'<path d="M-9 -4 l-6 -4 M-9 2 l-7 0 M-9 8 l-6 4 M9 -4 l6 -4 M9 2 l7 0 M9 8 l6 4" stroke="{INK}" stroke-width="2"/>'
             f'<ellipse cx="0" cy="2" rx="9" ry="12" fill="{col}" stroke="{INK}" stroke-width="2"/>'
             f'<circle cx="0" cy="-11" r="5" fill="{INK}"/></g>')
T['crazy_bugs'] = svg(
    '<circle cx="160" cy="90" r="60" fill="#3a4a2e" opacity=".6"/>' + bugs +
    f'<circle cx="160" cy="90" r="20" fill="none" stroke="#ff4d4d" stroke-width="3"/>'
    '<path d="M160 62 v16 M160 102 v16 M132 90 h16 M172 90 h16" stroke="#ff4d4d" stroke-width="3" stroke-linecap="round"/>',
    bgrad('#22301c', '#4b5e33'))

# 5. card duel — 부채꼴로 펼친 색깔 카드
def card(x, y, rot, col, sym):
    return (f'<g transform="translate({x},{y}) rotate({rot})"><rect x="-32" y="-48" width="64" height="96" rx="9" fill="#fff" {S}/>'
            f'<rect x="-25" y="-41" width="50" height="82" rx="6" fill="{col}"/>'
            f'<ellipse cx="0" cy="0" rx="20" ry="30" fill="#fff" transform="rotate(25)"/>'
            f'<text x="0" y="10" text-anchor="middle" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="28" fill="{col}">{sym}</text></g>')
T['card_duel'] = svg(
    card(105, 100, -24, '#e5533d', '7') + card(140, 88, -8, '#3b7ddd', '⇄') +
    card(178, 88, 8, '#34a853', '+2') + card(214, 100, 24, '#222', '★') +
    f'<text x="160" y="30" text-anchor="middle" font-family="Arial Black,Arial,sans-serif" font-size="22" font-weight="900" fill="#ffd54a" stroke="{INK}" stroke-width="1.5">VS</text>',
    bgrad('#1f6f54', '#0f4a38'))

# 6. noun word chain — 끝말잇기 말풍선
def bubble(x, y, w, txt, col):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="44" rx="22" fill="{col}" {S}/>'
            f'<text x="{x + w / 2}" y="{y + 30}" text-anchor="middle" font-family="Malgun Gothic,Apple SD Gothic Neo,sans-serif" font-size="22" font-weight="700" fill="{INK}">{txt}</text>')
T['noun_word_chain'] = svg(
    bubble(18, 22, 86, '사과', '#ffd0c4') + bubble(118, 68, 86, '과자', '#fff0a8') + bubble(216, 114, 92, '자동차', '#c8f0d4') +
    f'<path d="M92 70 q10 18 24 18" fill="none" {S}/><path d="M108 82 l8 6 l-9 4" fill="none" {S}/>'
    f'<path d="M192 116 q10 18 22 18" fill="none" {S}/><path d="M206 128 l8 6 l-9 4" fill="none" {S}/>'
    '<text x="40" y="150" font-family="Malgun Gothic,sans-serif" font-size="40" font-weight="900" fill="#3b7ddd" opacity=".18">가나다</text>',
    bgrad('#eaf2ff', '#d7e6ff'))

# 7. soccer — 골대, 다이빙하는 골키퍼, 날아가는 공
net = ''.join(f'<path d="M{x} 40 V112" stroke="#fff" stroke-width="1" opacity=".6"/>' for x in range(84, 240, 10))
net += ''.join(f'<path d="M80 {y} H240" stroke="#fff" stroke-width="1" opacity=".6"/>' for y in range(48, 112, 10))
stripes = ''.join(f'<rect x="0" y="{y}" width="320" height="12" fill="#4fae4f"/>' for y in range(112, 180, 24))
T['soccer'] = svg(
    '<rect x="0" y="112" width="320" height="68" fill="#5cc05c"/>' + stripes + net +
    '<path d="M80 112 V36 H240 V112" fill="none" stroke="#fff" stroke-width="6" stroke-linejoin="round"/>'
    '<path d="M60 150 Q160 140 260 150" fill="none" stroke="#fff" stroke-width="3" opacity=".8"/>'
    # 골키퍼 (오른쪽으로 다이빙)
    f'<g transform="rotate(-28 175 80)"><rect x="160" y="70" width="40" height="22" rx="10" fill="#ffb43b" {S}/>'
    f'<circle cx="208" cy="80" r="10" fill="#ffd9b0" {S}/><circle cx="226" cy="76" r="6" fill="#fff" {S}/><circle cx="148" cy="74" r="6" fill="#fff" {S}/>'
    f'<path d="M160 84 l-22 8" {S} stroke-width="7"/></g>'
    # 공 (왼쪽 위 구석으로)
    '<path d="M150 160 Q120 110 104 62" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="5 6"/>'
    f'<circle cx="102" cy="58" r="12" fill="#fff" {S}/><path d="M102 52 l5 4 l-2 6 h-6 l-2 -6Z" fill="{INK}"/>',
    bgrad('#1d3b7a', '#3a74c4'))

# 8. car race — 위에서 본 도로, 빨간 차, 고깔
def car(x, y, col):
    return (f'<g transform="translate({x},{y})"><rect x="-16" y="-28" width="32" height="56" rx="10" fill="{col}" {S}/>'
            f'<rect x="-11" y="-16" width="22" height="14" rx="3" fill="#bfe6ff" {S} stroke-width="2"/>'
            f'<rect x="-20" y="-20" width="5" height="12" rx="2" fill="{INK}"/><rect x="15" y="-20" width="5" height="12" rx="2" fill="{INK}"/>'
            f'<rect x="-20" y="10" width="5" height="12" rx="2" fill="{INK}"/><rect x="15" y="10" width="5" height="12" rx="2" fill="{INK}"/></g>')
def cone(x, y):
    return f'<path d="M{x - 9} {y + 10} L{x} {y - 12} L{x + 9} {y + 10}Z" fill="#ff8a2a" {S} stroke-width="2"/><path d="M{x - 5} {y} h10" stroke="#fff" stroke-width="3"/>'
T['car_race'] = svg(
    '<rect x="70" y="0" width="180" height="180" fill="#4a4f5a"/>'
    '<rect x="62" y="0" width="8" height="180" fill="#fff"/><rect x="250" y="0" width="8" height="180" fill="#fff"/>'
    + ''.join(f'<rect x="62" y="{y}" width="8" height="12" fill="#e5533d"/><rect x="250" y="{y}" width="8" height="12" fill="#e5533d"/>' for y in range(0, 180, 24))
    + ''.join(f'<rect x="{x}" y="{y}" width="5" height="18" fill="#ffd54a"/>' for x in (128, 188) for y in range(-6, 180, 36))
    + cone(160, 40) + cone(220, 62) + car(220, 130, '#e5533d') + car(100, 52, '#3b7ddd')
    + '<path d="M212 162 v14 M228 162 v14" stroke="#fff" stroke-width="3" opacity=".6"/>',
    bgrad('#69b85a', '#4e9944'))

# 9. dots and boxes — 점과 선, 색칠된 상자
n, gx, gy, st = 5, 80, 18, 36
dots = boxes = lines = ''
owned = {(0, 0): '#ff9a8a', (1, 0): '#ff9a8a', (0, 1): '#8ab8ff', (2, 1): '#8ab8ff', (1, 2): '#ff9a8a', (3, 3): '#8ab8ff'}
for (c, r), col in owned.items():
    boxes += f'<rect x="{gx + c * st}" y="{gy + r * st}" width="{st}" height="{st}" fill="{col}"/>'
    boxes += f'<text x="{gx + c * st + 18}" y="{gy + r * st + 25}" text-anchor="middle" font-family="Arial Black,sans-serif" font-size="16" fill="#fff">{"A" if col == "#ff9a8a" else "B"}</text>'
rr = random.Random(5)
for r in range(n):
    for c in range(n - 1):
        if (c, r) in owned or (c, r - 1) in owned or rr.random() < 0.45:
            lines += f'<path d="M{gx + c * st} {gy + r * st} h{st}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
for c in range(n):
    for r in range(n - 1):
        if (c, r) in owned or (c - 1, r) in owned or rr.random() < 0.45:
            lines += f'<path d="M{gx + c * st} {gy + r * st} v{st}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
dots = ''.join(f'<circle cx="{gx + c * st}" cy="{gy + r * st}" r="6" fill="#fff" {S}/>' for r in range(n) for c in range(n))
T['dots_boxes'] = svg(boxes + lines + dots +
    f'<path d="M224 54 h36" stroke="#e5533d" stroke-width="4" stroke-dasharray="5 5" stroke-linecap="round"/>'
    f'<path d="M262 60 l14 22 l-8 -2 l-4 8 l-4 -2 l4 -8 l-8 0Z" fill="#fff" {S} stroke-width="2"/>',
    bgrad('#fff8e6', '#ffeec2'))

# 10. english word — 사과 그림과 글자 타일
tiles = ''
for i, ch in enumerate('APPLE'):
    x = 150 + i * 32
    filled = i < 3
    tiles += (f'<rect x="{x}" y="96" width="28" height="34" rx="6" fill="{"#ffd54a" if filled else "#fff"}" {S}/>'
              + (f'<text x="{x + 14}" y="121" text-anchor="middle" font-family="Arial Black,Arial,sans-serif" font-size="20" font-weight="900" fill="{INK}">{ch}</text>' if filled else ''))
T['english_word'] = svg(
    f'<circle cx="86" cy="98" r="44" fill="#e5533d" {S}/>'
    '<ellipse cx="70" cy="80" rx="10" ry="14" fill="#fff" opacity=".45"/>'
    f'<path d="M86 56 q-2 -14 6 -22" fill="none" {S}/><path d="M92 40 q20 -8 28 6 q-18 8 -28 -6Z" fill="#5fc25f" {S}/>'
    + tiles +
    '<text x="232" y="62" text-anchor="middle" font-family="Arial Black,Arial,sans-serif" font-size="30" font-weight="900" fill="#3b7ddd">ABC</text>'
    + ''.join(f'<path d="M{x} 150 l4 8 l9 1 l-7 6 l2 9 l-8 -5 l-8 5 l2 -9 l-7 -6 l9 -1Z" fill="#ffd54a" {S} stroke-width="2"/>' for x in (180, 214, 248)),
    bgrad('#e9f7ff', '#cdeaff'))

# 11. hidden object — 방 안 장면과 돋보기 속 숨은 열쇠
T['hidden_object'] = svg(
    '<rect x="0" y="130" width="320" height="50" fill="#a8744a"/>'
    f'<rect x="30" y="30" width="80" height="60" fill="#bfe6ff" {S}/><path d="M70 30 v60 M30 60 h80" stroke="{INK}" stroke-width="3"/>'
    f'<rect x="220" y="70" width="70" height="62" fill="#8a5a3b" {S}/><path d="M220 92 h70 M220 112 h70" stroke="{INK}" stroke-width="2"/>'
    f'<circle cx="245" cy="58" r="10" fill="#e5533d" {S}/><path d="M245 68 v2" {S}/>'
    f'<rect x="20" y="104" width="70" height="30" rx="6" fill="#6c4fb8" {S}/>'
    f'<path d="M140 130 q20 -40 40 0Z" fill="#7bd35a" {S}/>'
    # 돋보기
    f'<circle cx="176" cy="78" r="38" fill="#fffbe0" {S} stroke-width="6"/>'
    f'<path d="M203 105 l26 26" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><path d="M203 105 l26 26" stroke="#8a5a3b" stroke-width="7" stroke-linecap="round"/>'
    f'<circle cx="164" cy="78" r="10" fill="none" stroke="#e0a800" stroke-width="5"/><path d="M174 78 h22 m-8 0 v8 m-7 -8 v6" stroke="#e0a800" stroke-width="5" stroke-linecap="round"/>'
    '<path d="M146 50 l6 6 M206 52 l-6 6 M176 36 v8" stroke="#ffb43b" stroke-width="3" stroke-linecap="round"/>',
    bgrad('#f6e3c4', '#f0cf9e'))

# 12. memory game — 뒤집힌 카드와 짝 맞춘 하트
cards = ''
for i in range(8):
    c, r = i % 4, i // 4
    x, y = 52 + c * 56, 22 + r * 72
    if i in (1, 6):
        cards += (f'<rect x="{x}" y="{y}" width="46" height="62" rx="8" fill="#fff" {S}/>'
                  f'<path d="M{x + 23} {y + 46} l-14 -15 a8 8 0 0 1 14 -10 a8 8 0 0 1 14 10Z" fill="#e5533d" {S} stroke-width="2"/>')
    elif i == 3:
        cards += (f'<rect x="{x}" y="{y}" width="46" height="62" rx="8" fill="#fff" {S}/>'
                  f'<circle cx="{x + 23}" cy="{y + 31}" r="12" fill="#ffd54a" {S} stroke-width="2"/>')
    else:
        cards += (f'<rect x="{x}" y="{y}" width="46" height="62" rx="8" fill="#7c5cff" {S}/>'
                  f'<text x="{x + 23}" y="{y + 40}" text-anchor="middle" font-family="Arial Black,sans-serif" font-size="24" fill="#fff" opacity=".8">?</text>')
T['memory_game'] = svg(cards +
    '<path d="M98 54 Q170 100 210 128" fill="none" stroke="#ffb43b" stroke-width="3" stroke-dasharray="5 6"/>'
    + ''.join(f'<path d="M{x} {y} l3 6 l7 1 l-5 5 l1 7 l-6 -3 l-6 3 l1 -7 l-5 -5 l7 -1Z" fill="#ffd54a" {S} stroke-width="1.5"/>' for x, y in ((30, 90), (286, 30), (290, 150))),
    bgrad('#efe9ff', '#d9ccff'))

# 13. micro survivor — 레트로 픽셀: 가운데 생존자를 둘러싼 적과 경험치 보석
rnd = random.Random(8)
px = ''
for i in range(22):
    a = rnd.random() * math.tau
    d = 46 + rnd.random() * 70
    x, y = 160 + math.cos(a) * d * 1.4, 90 + math.sin(a) * d * 0.7
    px += f'<rect x="{x:.0f}" y="{y:.0f}" width="12" height="12" fill="{rnd.choice(["#ff4d6d", "#ff8a2a", "#b06ad9"])}"/><rect x="{x + 3:.0f}" y="{y + 3:.0f}" width="2" height="3" fill="#000"/><rect x="{x + 7:.0f}" y="{y + 3:.0f}" width="2" height="3" fill="#000"/>'
for i in range(10):
    x, y = 60 + rnd.random() * 200, 20 + rnd.random() * 140
    px += f'<path d="M{x:.0f} {y - 5:.0f} l4 5 l-4 5 l-4 -5Z" fill="#35e0ff"/>'
grid = ''.join(f'<path d="M{x} 0 V180" stroke="#1e3a5a" stroke-width="1"/>' for x in range(0, 320, 16)) + ''.join(f'<path d="M0 {y} H320" stroke="#1e3a5a" stroke-width="1"/>' for y in range(0, 180, 16))
T['micro_survivor_80el'] = svg(grid +
    '<circle cx="160" cy="90" r="34" fill="none" stroke="#35e0ff" stroke-width="2" stroke-dasharray="4 4" opacity=".7"/>' + px +
    '<rect x="152" y="80" width="16" height="20" fill="#7dff8a"/><rect x="155" y="84" width="3" height="4" fill="#000"/><rect x="162" y="84" width="3" height="4" fill="#000"/>'
    '<path d="M170 90 h40" stroke="#fff59d" stroke-width="3"/><path d="M150 90 h-40" stroke="#fff59d" stroke-width="3"/>'
    '<rect x="10" y="10" width="120" height="8" fill="#123"/><rect x="10" y="10" width="78" height="8" fill="#35e0ff"/>',
    bgrad('#081a2e', '#0d2c48'))

# 14. spot the difference — 두 그림과 빨간 동그라미
def scene(x, diff):
    s = (f'<rect x="{x}" y="28" width="130" height="124" rx="8" fill="#bfe6ff" {S}/>'
         f'<rect x="{x}" y="118" width="130" height="34" fill="#7bd35a"/>'
         f'<rect x="{x + 22}" y="78" width="52" height="44" fill="#ffd0a0" {S}/>'
         f'<path d="M{x + 16} 80 L{x + 48} 52 L{x + 80} 80Z" fill="{"#3b7ddd" if diff else "#e5533d"}" {S}/>'
         f'<rect x="{x + 40}" y="98" width="16" height="24" fill="#8a5a3b" {S} stroke-width="2"/>'
         f'<rect x="{x + 96}" y="90" width="8" height="30" fill="#8a5a3b"/><circle cx="{x + 100}" cy="84" r="16" fill="#4caf6a" {S}/>')
    s += f'<circle cx="{x + 108}" cy="46" r="10" fill="#ffd54a" {S} stroke-width="2"/>' if not diff else ''
    s += f'<circle cx="{x + 92}" cy="82" r="5" fill="#e5533d"/>' if diff else ''
    s += f'<rect x="{x}" y="28" width="130" height="124" rx="8" fill="none" {S}/>'
    return s
T['spot_the_difference'] = svg(scene(20, False) + scene(170, True) +
    '<circle cx="218" cy="66" r="22" fill="none" stroke="#ff2d55" stroke-width="4"/>'
    '<circle cx="278" cy="46" r="16" fill="none" stroke="#ff2d55" stroke-width="4"/>'
    '<circle cx="262" cy="82" r="12" fill="none" stroke="#ff2d55" stroke-width="4"/>',
    bgrad('#fff3e6', '#ffe0c2'))

# 15. block world — 아이소메트릭 블록 더미와 나무
def iso(gx, gy, gz, top, left, right, size=16):
    ox, oy = 160, 114
    x = ox + (gx - gy) * size
    y = oy + (gx + gy) * size * 0.5 - gz * size
    h = size
    t = f'{x},{y - h * .5} {x + h},{y} {x},{y + h * .5} {x - h},{y}'
    l = f'{x - h},{y} {x},{y + h * .5} {x},{y + h * 1.5} {x - h},{y + h}'
    r = f'{x + h},{y} {x},{y + h * .5} {x},{y + h * 1.5} {x + h},{y + h}'
    sw = f'stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"'
    return f'<polygon points="{t}" fill="{top}" {sw}/><polygon points="{l}" fill="{left}" {sw}/><polygon points="{r}" fill="{right}" {sw}/>'
GR = ('#6cc04a', '#8a5f3c', '#704b2e'); ST = ('#a9a9ad', '#8a8a8e', '#77777b'); BR = ('#c4553f', '#a8432f', '#8f3727')
LG = ('#b08a57', '#8a6a3f', '#74582f'); LF = ('#4fae4a', '#3f923b', '#357d31'); GL = ('#d8f1ff', '#bfe4f7', '#a9d7ee'); LP = ('#ffe08a', '#ffd25e', '#f5c242')
blocks = []
for gx in range(-2, 3):
    for gy in range(-2, 3):
        blocks.append((gx, gy, 0, GR))
blocks += [(1, -1, 1, BR), (1, 0, 1, BR), (1, 1, 1, BR), (1, -1, 2, BR), (1, 1, 2, GL), (1, 0, 2, LP),
           (-1, 1, 1, ST), (0, 2, 1, ST), (-2, -2, 1, LG), (-2, -2, 2, LG), (-2, -2, 3, LG),
           (-2, -2, 4, LF), (-1, -2, 4, LF), (-2, -1, 4, LF), (-1, -1, 4, LF)]
blocks.sort(key=lambda b: (b[0] + b[1], b[2]))
T['block_world'] = svg(
    '<ellipse cx="60" cy="40" rx="34" ry="12" fill="#fff" opacity=".85"/><ellipse cx="260" cy="30" rx="28" ry="10" fill="#fff" opacity=".85"/>'
    + ''.join(iso(*b[:3], *b[3]) for b in blocks),
    bgrad('#7cc4ff', '#d4ecff'))

# 16. neon dash — 네온 큐브가 가시를 뛰어넘음
def glow(id_, col):
    return f'<filter id="{id_}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
neon_bg = ('<defs>' + grad('bg', '#120a2e', '#2a0f4a') + glow('g', '') + '</defs><rect width="320" height="180" fill="url(#bg)"/>'
           + ''.join(f'<path d="M{x} 140 L{160 + (x - 160) * 3} 180" stroke="#ff2ecb" stroke-width="1" opacity=".5"/>' for x in range(0, 330, 32))
           + ''.join(f'<path d="M0 {y} H320" stroke="#ff2ecb" stroke-width="1" opacity=".4"/>' for y in (148, 158, 172)))
T['neon_dash'] = svg(
    '<path d="M0 140 H320" stroke="#35e0ff" stroke-width="3" filter="url(#g)"/>'
    + ''.join(f'<rect x="{x}" y="{30 + h}" width="8" height="{40 - h}" fill="#35e0ff" opacity=".35"/>' for x, h in zip(range(200, 312, 12), (20, 6, 14, 2, 24, 10, 0, 18, 8, 28)))
    + ''.join(f'<path d="M{x} 140 l12 -24 l12 24Z" fill="#1a0a2e" stroke="#ff2ecb" stroke-width="3" stroke-linejoin="round" filter="url(#g)"/>' for x in (140, 164, 240))
    + '<path d="M70 122 Q120 40 168 70" fill="none" stroke="#ffe066" stroke-width="2" stroke-dasharray="4 5" opacity=".8"/>'
    + '<g transform="rotate(30 170 70)"><rect x="154" y="54" width="32" height="32" rx="3" fill="#ffe066" stroke="#fff" stroke-width="3" filter="url(#g)"/><rect x="163" y="63" width="14" height="14" fill="#ff8a2a"/></g>',
    neon_bg)

# 17. neon geometry dash — 큐브 → 포털 → 비행선
T['neon_geometry_dash'] = svg(
    '<path d="M0 150 H320" stroke="#35e0ff" stroke-width="3" filter="url(#g)"/>'
    '<rect x="40" y="118" width="32" height="32" rx="3" fill="#7dff8a" stroke="#fff" stroke-width="3" filter="url(#g)"/><rect x="49" y="127" width="14" height="14" fill="#1a7a3a"/>'
    '<path d="M76 134 h50" stroke="#7dff8a" stroke-width="3" stroke-dasharray="6 6" opacity=".7"/>'
    '<ellipse cx="150" cy="100" rx="16" ry="48" fill="none" stroke="#ff2ecb" stroke-width="6" filter="url(#g)"/>'
    '<ellipse cx="150" cy="100" rx="8" ry="38" fill="#ff2ecb" opacity=".25"/>'
    '<path d="M174 100 C200 100 210 70 236 70" fill="none" stroke="#ffe066" stroke-width="3" stroke-dasharray="6 6" opacity=".7"/>'
    '<g transform="translate(262,66) rotate(-12)" filter="url(#g)"><path d="M-26 6 L18 -6 L30 4 L-20 16Z" fill="#ffe066" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>'
    '<rect x="-6" y="-14" width="16" height="16" rx="2" fill="#7dff8a" stroke="#fff" stroke-width="2"/><path d="M-28 10 h-16" stroke="#ff8a2a" stroke-width="5" stroke-linecap="round"/></g>'
    + ''.join(f'<rect x="{x}" y="{y}" width="40" height="10" fill="none" stroke="#35e0ff" stroke-width="2" opacity=".6"/>' for x, y in ((200, 30), (250, 120), (110, 20))),
    neon_bg)

# 18. world runner 2km — 트랙을 달리는 러너와 허들, 지구본
lanes = ''.join(f'<path d="M0 {y} H320" stroke="#fff" stroke-width="2" opacity=".7"/>' for y in (128, 152, 176))
T['world_runner_2km'] = svg(
    f'<circle cx="262" cy="44" r="28" fill="#4fb0ff" {S}/><path d="M246 30 q10 6 6 16 q-8 4 -10 14 M268 20 q-4 12 8 16 q10 0 8 14 M258 62 q6 -6 14 -2" fill="none" stroke="#4caf6a" stroke-width="6" stroke-linecap="round"/>'
    '<rect x="0" y="116" width="320" height="64" fill="#d9603b"/>' + lanes +
    # 허들
    f'<path d="M196 140 v-28 M226 140 v-28" {S}/><rect x="192" y="106" width="38" height="8" fill="#fff" {S} stroke-width="2"/>'
    # 러너
    f'<circle cx="112" cy="58" r="11" fill="#ffd9b0" {S}/>'
    f'<path d="M108 70 l-6 30" {S} stroke-width="9"/><path d="M108 70 l-6 30" stroke="#3b7ddd" stroke-width="5" stroke-linecap="round"/>'
    f'<path d="M106 76 l18 10 l10 -8 M106 76 l-16 4 l-8 12" fill="none" {S} stroke-width="5"/>'
    f'<path d="M102 100 l18 12 l4 18 M102 100 l-10 16 l-18 4" fill="none" {S} stroke-width="6"/>'
    '<path d="M40 70 h30 M30 86 h36 M44 102 h24" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".8"/>'
    f'<rect x="20" y="16" width="64" height="30" rx="8" fill="#fff" {S}/>'
    f'<text x="52" y="38" text-anchor="middle" font-family="Arial Black,Arial,sans-serif" font-size="18" font-weight="900" fill="{INK}">2km</text>',
    bgrad('#ffd27a', '#ff9f68'))

# 19. car race 2p — 굽은 서킷에서 나란히 달리는 빨강(1P)·파랑(2P) 차
def topcar(x, y, rot, col, num):
    return (f'<g transform="translate({x},{y}) rotate({rot})"><rect x="-26" y="-14" width="52" height="28" rx="9" fill="{col}" {S}/>'
            f'<rect x="4" y="-10" width="11" height="20" rx="3" fill="#bfe6ff" {S} stroke-width="2"/>'
            f'<rect x="-18" y="-10" width="15" height="20" rx="3" fill="#fff" opacity=".9"/>'
            f'<text x="-10" y="5" text-anchor="middle" font-family="Arial Black,Arial,sans-serif" font-size="13" font-weight="900" fill="{INK}">{num}</text>'
            f'<rect x="-16" y="-19" width="12" height="5" rx="2" fill="{INK}"/><rect x="8" y="-19" width="12" height="5" rx="2" fill="{INK}"/>'
            f'<rect x="-16" y="14" width="12" height="5" rx="2" fill="{INK}"/><rect x="8" y="14" width="12" height="5" rx="2" fill="{INK}"/></g>')
road = 'M-20 150 C 80 150, 110 40, 200 40 S 300 90, 340 70'
T['car_race_2p'] = svg(
    f'<path d="{road}" fill="none" stroke="#fff" stroke-width="96"/>'
    f'<path d="{road}" fill="none" stroke="#e5533d" stroke-width="96" stroke-dasharray="16 16"/>'
    f'<path d="{road}" fill="none" stroke="#4a4f5a" stroke-width="82"/>'
    f'<path d="{road}" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="14 14" opacity=".6"/>'
    + ''.join(f'<rect x="{232 + (k % 2) * 10}" y="{4 + (k // 2) * 10}" width="10" height="10" fill="{"#111" if (k + k // 2) % 2 else "#fff"}" transform="rotate(10 240 40)"/>' for k in range(16))
    + topcar(118, 92, -52, '#e5533d', '1') + topcar(168, 70, -32, '#3b7ddd', '2')
    + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#3d9140" {S} stroke-width="2.5"/>' for x, y, r in ((40, 40, 16), (290, 150, 18), (250, 165, 11), (20, 90, 10)))
    + f'<rect x="200" y="122" width="60" height="30" rx="8" fill="#fff" {S}/>'
    f'<text x="230" y="144" text-anchor="middle" font-family="Arial Black,Arial,sans-serif" font-size="17" font-weight="900" fill="{INK}">VS</text>',
    bgrad('#69b85a', '#4e9944'))

for name, s in T.items():
    os.makedirs(os.path.join(ROOT, name), exist_ok=True)
    with open(os.path.join(ROOT, name, 'thumb.svg'), 'w', encoding='utf-8') as f:
        f.write(s)
print(len(T), 'thumbnails')
