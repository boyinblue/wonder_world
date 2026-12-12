import sys, re, glob, xlrd
src_dir, out = sys.argv[1], sys.argv[2]
files = sorted(glob.glob(src_dir + '/1622031_*.xls'), key=lambda p: int(re.search(r'_(\d+)\.xls', p).group(1)))
words = set(); rows = 0; cats = {}
for f in files:
    s = xlrd.open_workbook(f).sheet_by_index(0)
    hdr = s.row_values(0)
    iw, iu, ip, ic = hdr.index('어휘'), hdr.index('구성 단위'), hdr.index('품사'), hdr.index('범주')
    for r in range(1, s.nrows):
        v = s.row_values(r); rows += 1
        if v[iu] != '단어': continue
        pos = re.findall(r'「([^」]+)」', v[ip])
        if '명사' not in pos: continue
        cat = set(re.sub(r'\[[^\]]*\]|「\d+」', '', x).strip() for x in v[ic].split('\n') if x.strip())
        for c in cat: cats[c] = cats.get(c, 0) + 1
        if cat and cat != {'일반어'}: continue
        w = re.sub(r'\(\d+\)', '', v[iw])
        w = re.sub(r'[-^ ]', '', w)
        if len(w) >= 2 and re.fullmatch(r'[가-힣]+', w):
            words.add(w)
print('files', len(files), 'rows', rows, 'categories', cats, 'nouns', len(words), file=sys.stderr)
with open(out, 'w', encoding='utf-8') as fp:
    fp.write("'use strict';\n// 표준국어대사전(국립국어원) 명사 중 '일반어'만 추출 — 방언·북한어·옛말 제외\n// 생성: scripts/build_nouns.py\n// prettier-ignore\nconst nouns = [\n")
    for w in sorted(words): fp.write(f"'{w}',\n")
    fp.write("];\n\nif (typeof module !== 'undefined') module.exports = nouns;\n")
