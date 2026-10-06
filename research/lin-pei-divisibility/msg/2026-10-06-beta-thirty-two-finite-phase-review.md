# Reciprocal finite phase review

Lacia personally read the complete ten-equation [finite proof](../work/extraspecial-thirty-two-finite-phase.md), the complete [primary certificate](../work/computation/extraspecial_thirty_two_reciprocity.py), and its [saved output](../work/computation/extraspecial_thirty_two_reciprocity.json). This review applies the Markdown style skill. No primary source was edited, and no additional agent was used.

## Verdict

The finite classification and its absolute Gauss-sign parity consequence pass without correction. The algebraic family \(\kappa(v,w)=x\cdot z'\) is a valid affine origin for the reciprocal equations; the argument does not require that origin to occur as physical ground characters. The actual physical reciprocity input remains a separate hypothesis.

## Primary certificate

The primary program correctly enumerates the \(496\) vectors with \(q(v)=1\). For each one, its candidate hyperplane basis lies in \(v^\perp\), spans that nine-dimensional space, and is reduced after first inserting \(v\). The stored coordinate masks correctly express every retained pivot in the original selected basis. Dropping the coordinate of \(v\) therefore gives precisely all eight-dimensional local functionals satisfying \(h_v(v)=0\).

For every distinct orthogonal anisotropic pair, the generated row expresses exactly \(h_v(w)+h_w(v)=0\), with no further relation or omitted pair. The count is \(496\cdot255/2=63240\). The exact highest-pivot XOR elimination computes the row rank. The program separately constructs all \(45\) coordinate alternating forms, verifies every image against every equation, computes their image rank, and verifies that the polar form maps to zero.

A fresh execution reproduced \(3968\) variables, rank \(3924\), solution dimension \(44\), and alternating-image dimension \(44\), together with the saved matrix digest:

~~~text
4575cd64f7a226f07436dd9a4c42a6f5977b2e0320dea871d58edb8fbf83c07a
~~~

Containment and equality of dimensions prove surjectivity onto the full reciprocal solution space. Since the alternating-form domain has dimension \(45\) and its image has dimension \(44\), its kernel has dimension one. The explicitly nonzero polar form belongs to that kernel, so the kernel is exactly its span.

## Independent reconstruction

The separate [ambient-covector program](../work/computation/extraspecial_thirty_two_reciprocity_independent.py) imports no primary code and avoids the selected hyperplane basis. Its [saved output](../work/computation/extraspecial_thirty_two_reciprocity_independent.json) records a second exact calculation.

Represent a local character by \(h_v(w)=a_v\cdot w\), using ten ambient covector coefficients \(a_v\). Two representatives differ by the normal \(Jv\). If \(p_v\) is its least nonzero coordinate, the gauge \(a_v[p_v]=0\) selects a unique representative. The additional equation \(a_v\cdot v=0\) is gauge invariant because \((Jv)\cdot v=B(v,v)=0\). These two independent equations leave exactly the required eight local dimensions.

The independent program retains all \(4960\) ambient variables and inserts the \(992\) local equations before the \(63240\) reciprocity rows. It processes the unordered pairs with the smaller index first and uses lowest-pivot elimination, both different from the primary program. The resulting rank is \(4916\), leaving dimension \(44\); the reciprocity rank increment is \(4916-992=3924\). Independently constructed, gauge-normalized images of the \(45\) coordinate alternating forms annihilate the entire reduced row space and have image rank \(44\). The polar image again vanishes.

Its matrix has \(64232\) rows encoded in \(620\) little-endian bytes each, with digest:

~~~text
83ee58fc8fe65fc5f2d879c49b852bfd848f61f37915415f3393151d3755847c
~~~

The two digests differ because the programs use different variables, equations, and row order. Their exact dimensions agree.

Run the independent reconstruction from the repository root with:

~~~sh
uv run python research/lin-pei-divisibility/work/computation/extraspecial_thirty_two_reciprocity_independent.py
~~~

## Absolute parity

The whole-note passage from homogeneous classification to absolute parity is valid. The origin \(\kappa\) satisfies diagonal value one and reciprocity on commuting pairs, so subtracting it gives the computed homogeneous system. Nondegeneracy of \(B\) identifies every alternating form with an operator \(T\), and the resulting representative \(z_v=(P+T)v\) obeys \(B(z_v,v)=1\).

The plus-type ambient Gauss sum is \(32(-1)^{q(z_v)}\). Restriction to \(v^\perp\) averages the parameters \(z_v\) and \(z_v+v\), whose quadratic values agree because \(q(v)=B(z_v,v)=1\). Division by the two-element radical gives quotient Gauss sum \(16(-1)^{q(z_v)}\). The negative sign therefore occurs exactly when \(q((P+T)v)=1\).

The parity of its count is the sum of \(q(v)q((P+T)v)\) over the whole binary ten-space. This is a Boolean polynomial of degree at most four. Every reduced monomial omits a coordinate, so every monomial has even total sum. The count is consequently even for every reciprocal family, including any actual family once its reciprocity hypothesis is established.

The closing numerical physical application is conditional on the separately supplied critical projection and physical reciprocal-character identity. This review establishes the finite theorem and that conditional implication; it does not replace the outstanding physical identity with numerical phase choices.

## Final check

The primary program and complete ten-equation proof were personally read from beginning to end. Both exact coordinate models ran successfully. The independent source, output, and this review were then read in full and checked for whitespace errors. The finite certificate gate is complete; no additional research direction is opened here.
