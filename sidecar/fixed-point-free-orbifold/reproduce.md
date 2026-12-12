# Local reproduction

Each edition is a single UTF-8 TeX file with an inline bibliography. The two builds are independent. The papers need no private class, network access, bibliography processor, external graphic or executable mathematical code.

## Toolchain

The checked environment was TeX Live 2025 with XeTeX 0.999997, LaTeX2e 2025-11-01, latexmk 4.87 and xdvipdfmx 20250410. Both papers use the standard article class, fontspec, amsmath, amsthm, unicode-math, geometry, booktabs, enumitem, fancyhdr, needspace, xcolor and hyperref. The Chinese edition also uses ctex with xeCJK.

Both editions select TeX Gyre Pagella, TeX Gyre Heros and TeX Gyre Pagella Math by OpenType filename. The Chinese edition uses Fandol Song and Hei in regular and bold, and Fandol Kai in regular. The tested TeX Live distribution contains Fandol 0.3. On a more recent minimal installation the [archived Fandol package](https://ctan.org/pkg/fandol) may need to be installed separately.

## Verification of the supplied files

Run this command in the directory containing the manifest.

```sh
shasum -a 256 -c MANIFEST.sha256
```

On a system with GNU coreutils the equivalent command is `sha256sum -c MANIFEST.sha256`. The manifest covers both sources, both PDFs and all four review documents. It omits its own digest.

## Build

Start in the same directory with a fresh `build` directory. The following shell commands build one paper at a time and keep the supplied PDFs unchanged. The fixed epoch and distinct basenames are intentional. On a shared host, use its TeX lock and low-priority process wrapper for each latexmk invocation.

```sh
set -eu
export SOURCE_DATE_EPOCH=1797033600 FORCE_SOURCE_DATE=1 TZ=UTC
mkdir -p build/empty
for language in en zh
do
    job="lin-pei-orbifold-$language"
    mkdir -p "build/$language"
    cp "$language/$job.tex" "build/$language/"
    (
        cd "build/$language"
        export TEXMFHOME="$PWD/../empty"
        latexmk -norc -xelatex -no-shell-escape -interaction=nonstopmode \
            -halt-on-error -file-line-error "$job.tex"
    )
done
```

For a single edition, use only `en` or only `zh` in the loop. In an ordinary TeX installation the compiler command alone also works in a directory containing just the chosen source.

## Result

| Edition | Pages | Label keys | Numbered equations | Bibliography entries |
| --- | ---: | ---: | ---: | ---: |
| English | 22 | 75 | 53 | 22 |
| Chinese | 20 | 75 | 53 | 22 |

The final logs in the tested environment had no missing character, unresolved citation, unresolved reference, font substitution, overfull box or underfull box. Corresponding labels have the same numbers. Each source uses 134 internal references and 38 citation commands. All 81 display environments agree after translation of their text. The accompanying PDFs embed font subsets and have empty author fields.

```sh
cmp en/lin-pei-orbifold-en.pdf build/en/lin-pei-orbifold-en.pdf
cmp zh/lin-pei-orbifold-zh.pdf build/zh/lin-pei-orbifold-zh.pdf
```

On the tested stack the two independent builds produced identical XeTeX output for each language. Conversion with the same relative job names and epoch reproduced the respective PDF bytes. An absolute output filename, another font version or a different PDF driver can change the PDF identifier, subset prefixes or pagination. In that case compare the text, formulas, numbered statements and final log separately. These checks concern the documents. Mathematical review starts with the [proof dependencies](evidence.md).
