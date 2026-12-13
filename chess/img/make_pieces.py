"""체스 그림 생성기 — 이 폴더의 그림은 모두 이 스크립트로 새로 그린 것이다.

사용: python make_pieces.py   (chess/img 폴더에서 실행)
만드는 파일 (기존 파일과 크기·형식·배치 동일):
  - <색><기물>.png 12개, Empty.png : 49x49 RGBA, 바깥은 '투명한 흰색'
    (chess_view.py는 알파를 버리고 읽으므로 칸 바탕이 흰색으로 보인다)
  - objects.png / objects_transparency.png : 396x396 스프라이트 (getObjsFromImage.py 배치)
  - background.png : 792x494 창 배경
  - chess_icon.ico : 16/32/48px 아이콘
"""
from PIL import Image, ImageDraw, ImageFilter

S = 49          # 칸 크기
K = 8           # 슈퍼샘플링 배율 (크게 그린 뒤 줄여서 부드럽게)
G = S * K
INK = (29, 36, 51, 255)
COLORS = {
    'White': {'fill': (246, 242, 232, 255), 'shade': (214, 206, 188, 255), 'line': INK, 'mark': INK},
    'Black': {'fill': (52, 58, 74, 255), 'shade': (32, 36, 48, 255), 'line': INK, 'mark': (236, 230, 214, 255)},
}


def P(x, y):
    """49x49 기준 좌표 → 확대 좌표"""
    return (x * K, y * K)


def poly(d, pts, c, lw=1.6):
    d.polygon([P(*p) for p in pts], fill=c['fill'], outline=c['line'], width=int(lw * K))


def ellipse(d, x0, y0, x1, y1, c, lw=1.6, fill=None):
    d.ellipse([P(x0, y0), P(x1, y1)], fill=fill or c['fill'], outline=c['line'], width=int(lw * K))


def rrect(d, x0, y0, x1, y1, r, c, lw=1.6, fill=None):
    d.rounded_rectangle([P(x0, y0), P(x1, y1)], radius=r * K, fill=fill or c['fill'], outline=c['line'], width=int(lw * K))


def base(d, c, top=36, w=15):
    """모든 기물 공통 받침대"""
    rrect(d, 24.5 - w, top + 2.5, 24.5 + w, top + 7.5, 2.5, c)
    rrect(d, 24.5 - w + 3, top - 1, 24.5 + w - 3, top + 3.5, 2, c)


def pawn(d, c):
    base(d, c, 36, 12)
    poly(d, [(18, 36), (20.5, 26), (28.5, 26), (31, 36)], c)
    rrect(d, 16.5, 23.5, 32.5, 27.5, 2, c)
    ellipse(d, 18, 10, 31, 23, c)


def rook(d, c):
    base(d, c)
    poly(d, [(16, 36), (17.5, 17), (31.5, 17), (33, 36)], c)
    rrect(d, 14, 13, 35, 19, 1.5, c)
    for x in (14, 21.5, 29):          # 성벽 톱니
        rrect(d, x, 7, x + 6, 14, 1, c)
    d.line([P(18.5, 25), P(30.5, 25)], fill=c['mark'], width=int(1.6 * K))


def knight(d, c):
    base(d, c)
    # 말 머리 옆모습 (왼쪽을 봄)
    pts = [(15, 36), (17, 28), (22, 22), (16.5, 24.5), (12.5, 23), (11, 19.5), (18, 12),
           (21, 8), (22, 5), (24.5, 8.5), (28, 7.5), (33, 11), (35.5, 18), (36, 26), (34, 36)]
    poly(d, pts, c)
    d.line([P(28, 9), P(33, 14), P(34.5, 21)], fill=c['shade'], width=int(1.6 * K))   # 갈기
    d.ellipse([P(20, 13), P(22.6, 15.6)], fill=c['mark'])                                 # 눈
    d.ellipse([P(13, 20.2), P(14.6, 21.8)], fill=c['mark'])                               # 콧구멍


def bishop(d, c):
    base(d, c)
    poly(d, [(18.5, 36), (20.5, 28), (28.5, 28), (30.5, 36)], c)
    rrect(d, 16.5, 25.5, 32.5, 29.5, 2, c)
    ellipse(d, 17, 10, 32, 28, c)                      # 주교관
    ellipse(d, 22, 4.5, 27, 9.5, c, lw=1.4)            # 꼭대기 구슬
    d.line([P(27.5, 13), P(22.5, 20)], fill=c['mark'], width=int(2 * K))   # 갈라진 홈


def queen(d, c):
    base(d, c)
    poly(d, [(16, 36), (12, 13), (19, 25), (24.5, 10), (30, 25), (37, 13), (33, 36)], c)
    for x, y in ((12, 11.5), (24.5, 8), (37, 11.5)):
        ellipse(d, x - 2.6, y - 2.6, x + 2.6, y + 2.6, c, lw=1.4)
    d.line([P(17, 31), P(32, 31)], fill=c['mark'], width=int(1.6 * K))


def king(d, c):
    base(d, c)
    poly(d, [(16, 36), (14, 19), (35, 19), (33, 36)], c)
    rrect(d, 13, 16, 36, 21, 2, c)
    rrect(d, 22.5, 3, 26.5, 15.5, 1, c, lw=1.4)        # 십자가 세로
    rrect(d, 19, 6.5, 30, 10.5, 1, c, lw=1.4)          # 십자가 가로
    d.line([P(17.5, 29), P(31.5, 29)], fill=c['mark'], width=int(1.6 * K))


PIECES = {'Pawn': pawn, 'Rook': rook, 'Knight': knight, 'Bishop': bishop, 'Queen': queen, 'King': king}


def render(color, name):
    c = COLORS[color]
    big = Image.new('RGBA', (G, G), (255, 255, 255, 0))
    d = ImageDraw.Draw(big)
    PIECES[name](d, c)
    # 은은한 그림자
    shadow = big.split()[3].filter(ImageFilter.GaussianBlur(K * 1.2)).point(lambda a: a * 0.22)
    sh = Image.new('RGBA', (G, G), (0, 0, 0, 0)); sh.putalpha(shadow)
    out = Image.new('RGBA', (G, G), (255, 255, 255, 0))
    out.alpha_composite(sh, (int(1.2 * K), int(1.5 * K)))
    out.alpha_composite(big)
    small = out.resize((S, S), Image.LANCZOS)
    # 색을 흰 바탕과 미리 섞어 둔다: chess_view.py는 알파를 버리고 읽으므로
    # 반투명한 가장자리·그림자도 흰 칸 위에 올린 것처럼 자연스럽게 보인다
    px = small.load()
    for y in range(S):
        for x in range(S):
            r, g, b, a = px[x, y]
            t = a / 255
            px[x, y] = (round(r * t + 255 * (1 - t)), round(g * t + 255 * (1 - t)), round(b * t + 255 * (1 - t)), a)
    return small


def main():
    imgs = {}
    for color in ('White', 'Black'):
        for name in PIECES:
            im = render(color, name)
            im.save(f'{color}{name}.png')
            imgs[f'{color}{name}'] = im
    empty = Image.new('RGBA', (S, S), (255, 255, 255, 0))
    empty.save('Empty.png')

    # 스프라이트: getObjsFromImage.py가 쓰는 배치 (행, 열) → (row*49+1, col*49+1)
    back = ['Rook', 'Knight', 'Bishop', 'Queen', 'King', 'Bishop', 'Knight', 'Rook']
    sheet = Image.new('RGBA', (396, 396), (255, 255, 255, 0))
    for col in range(8):
        for row, key in ((0, 'Black' + back[col]), (1, 'BlackPawn'), (6, 'WhitePawn'), (7, 'White' + back[col])):
            sheet.alpha_composite(imgs[key], (col * 49 + 1, row * 49 + 1))
    sheet.save('objects_transparency.png')
    rgb = Image.new('RGB', (396, 396), (255, 255, 255))
    d = ImageDraw.Draw(rgb)
    for i in range(9):
        d.line([(i * 49, 0), (i * 49, 395)], fill=(200, 200, 200)); d.line([(0, i * 49), (395, i * 49)], fill=(200, 200, 200))
    rgb.paste(sheet, (0, 0), sheet)
    rgb.save('objects.png')

    # 창 배경: 부드러운 라벤더 그라데이션 (기존과 같은 크기, 비슷한 밝은 톤)
    W, H = 792, 494
    bg = Image.new('RGBA', (W, H))
    d = ImageDraw.Draw(bg)
    top, bot = (214, 206, 240), (190, 180, 226)
    for y in range(H):
        t = y / (H - 1)
        d.line([(0, y), (W, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)) + (255,))
    bg.save('background.png')

    # 아이콘: 흰 기사를 둥근 바탕 위에
    icon = Image.new('RGBA', (G, G), (0, 0, 0, 0))
    ImageDraw.Draw(icon).rounded_rectangle([0, 0, G - 1, G - 1], radius=10 * K, fill=(59, 111, 216, 255))
    icon.alpha_composite(render('White', 'Knight').resize((G, G), Image.LANCZOS))
    icon.resize((48, 48), Image.LANCZOS).save('chess_icon.ico', sizes=[(16, 16), (32, 32), (48, 48)])
    print('done')


if __name__ == '__main__':
    main()
