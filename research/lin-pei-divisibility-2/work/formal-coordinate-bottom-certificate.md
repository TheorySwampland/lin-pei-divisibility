# Formal coordinate bottom certificate

Research date: 2026-10-27. The [entry](../ENTRY.md) was read in full. A primitive polynomial identity for the entire fixed-coordinate state series gives an explicit bound on the absolute bottom weights of the residual module category. It can be certified by finitely many uniform formal vertex identities, with all nonconformal outputs retained. This is a new sufficient condition for the [bounded-bottom theorem](bounded-bottom-overorder.md), rather than a proof that generic holomorphy or maximality supplies that condition.

The argument uses the actual linear generalized-circle presentation and the integral action of explicitly bracketed state products on lowest spaces. It does not require an associative native algebra at two. A finite matrix of uniform formal identities is a convenient certificate format. Its polynomial degree bounds the actual bottom weight, not merely the number of possible weights.

## Actual lowest action

Let \(R\) be the supplied characteristic-zero DVR, with uniformizer \(\pi\) and residue field \(k\) of characteristic \(p\). Let \(A\) be an actual normalized fully coordinate-stable conformal vertex order of the target. Maximality is permitted but is not assumed in the theorem below. Use the nonnegative absolutely integer-graded residual category \(\mathcal C_A\) specified in the [bounded-bottom hypothesis](bounded-bottom-overorder.md#exact-residual-hypothesis), including its coordinate-stable subquotients.

For homogeneous \(a\in A_r\), define the actual state operations

\[
\begin{aligned}
a*b&=\sum_{i=0}^{r}\binom ri a_{i-1}b,\\
\mathsf C_q(a,b)&=\sum_{i=0}^{r}\binom ri a_{i-q-2}b,
&&q\ge0,\\
\mathsf S_j(a)&=T^{(j)}a-\binom{-r}{j}a,
&&j\ge1.
\end{aligned}
\tag{1}
\]

Extend them linearly across the finite homogeneous decomposition of each input. The exact linear relation module is

\[
O^{\mathrm{pres}}_0(A)
=\operatorname{span}_R
\{\mathsf C_q(a,b),\mathsf S_j(a):q\ge0,\ j\ge1\},
\qquad
Q_A=A/O^{\mathrm{pres}}_0(A).
\tag{2}
\]

This is the presentation used in the [cofinite-coordinate theorem](cofinite-coordinate-module.md#a-finite-space-acting-on-every-lowest-space). No product on the quotient \(Q_A\) is needed here.

Suppose that \(M\in\mathcal C_A\) has first nonzero grade \(h\). For a homogeneous state of weight \(r\), put \(o(a)=a_{r-1}\). The following are integral operator identities on \(M_h\):

\[
\boxed{
o(a*b)=o(a)o(b),\qquad
o(\mathsf C_q(a,b))=0,\qquad
o(\mathsf S_j(a))=0.
}
\tag{3}
\]

Here is a direct derivation retaining the residue-two case. The iterate identity is

\[
(a_m b)_n
=\sum_{j\ge0}(-1)^j\binom mj
\bigl(a_{m-j}b_{n+j}-(-1)^m b_{m+n-j}a_j\bigr).
\tag{4}
\]

Take \(a\) of weight \(r\), \(b\) of weight \(s\), and apply (4) to the summands in the first line of (1). In the first term, the rightmost mode of \(b\) has degree \(-(r-i+j)\), so on \(M_h\) only \(i=r,j=0\) survives. That term is \(a_{r-1}b_{s-1}\). In the second term, \(a_j\) kills \(M_h\) for \(j\ge r\). For \(0\le j<r\), its summed coefficient vanishes by

\[
\sum_{i=0}^{r}(-1)^i\binom ri\binom{i-1}{j}
=[x^j](1+x)^{-1}(-x)^r=0.
\tag{5}
\]

This proves the product assertion without cancelling an integer. For \(\mathsf C_q\), every first term strictly lowers the bottom input, and the second-term cancellation is instead

\[
\sum_{i=0}^{r}(-1)^i\binom ri\binom{i-q-2}{j}
=[x^j](1+x)^{-q-2}(-x)^r=0
\qquad(0\le j<r).
\tag{6}
\]

Finally, the supplied Hasse translation identity gives

\[
o(T^{(j)}a)
=(-1)^j\binom{r+j-1}{j}o(a)
=\binom{-r}{j}o(a).
\tag{7}
\]

All binomial coefficients in (4)–(7) are integers. Reduction and coordinate-stable subquotients therefore preserve (3). The product assertion concerns the action of the actual state \(a*b\); it does not infer that arbitrary classes in (2) have an associative product.

## A polynomial certificate for the full coordinate series

Use the actual fixed-coordinate series from the [coordinate lowest-space calculation](cofinite-coordinate-module.md#a-coordinate-state-reading-the-absolute-weight):

\[
Z(t)=U\bigl(x+t(x^{-1}+x^{-2})\bigr)\mathbf1
=\sum_{m\ge0}E_mt^m\in A[[t]].
\tag{8}
\]

Each coefficient is a finite actual state. On every bottom \(M_h\), the integral coordinate identity is

\[
o(Z(t))=(1+t)^h I.
\tag{9}
\]

Extend (1) coefficientwise to formal state series, so that the coefficient of each power of \(t\) uses finitely many operations. Define explicitly bracketed powers by

\[
Z^{*0}=\mathbf1,\qquad Z^{*(j+1)}=Z^{*j}*Z.
\tag{10}
\]

By (3),

\[
o(Z^{*j})=(1+t)^{jh}I
\quad\text{on }M_h.
\tag{11}
\]

Let

\[
F(t,Y)=\sum_{j=0}^{d}f_j(t)Y^j\in R[t,Y],
\qquad
\overline F\ne0\text{ in }k[t,Y].
\tag{12}
\]

Suppose that the actual coefficientwise relation

\[
\boxed{
\sum_{j=0}^{d}f_j(t)Z^{*j}
\in O^{\mathrm{pres}}_0(A)[[t]]+\pi A[[t]]
}
\tag{13}
\]

is supplied. The first term denotes series whose every coefficient belongs to the actual relation module (2). In particular, (13) retains whole state relations rather than only rational vacuum-Virasoro projections of those relations.

**Polynomial bottom theorem.** Write \(d=\deg_Y\overline F\) after removing coefficients that reduce to zero, and put

\[
D=\max_j\deg_t\overline f_j(t).
\tag{14}
\]

Then every nonzero \(M\in\mathcal C_A\) has bottom weight in the finite explicitly determined set

\[
\mathscr H_F
=\{h\in\mathbb Z_{\ge0}:\overline F(t,(1+t)^h)=0\text{ in }k[t]\},
\tag{15}
\]

and

\[
\boxed{|\mathscr H_F|\le d,\qquad \mathscr H_F\subseteq\{0,\ldots,D\}.}
\tag{16}
\]

To prove this, apply (3) and (11) to (13). On the nonzero space \(M_h\), the resulting scalar polynomial must vanish, giving (15). Distinct nonnegative integers give distinct rational functions \((1+t)^h\in k(t)\). A nonzero degree-\(d\) polynomial over the field \(k(t)\) has at most \(d\) roots.

For the weight bound, suppose \(h>D\). If \(j_0\) is the largest index with \(\overline f_{j_0}\ne0\), then the term \(\overline f_{j_0}(t)(1+t)^{j_0h}\) has degree \(\deg\overline f_{j_0}+j_0h\). Every term with index \(j<j_0\) has degree at most \(D+jh<j_0h\). Thus the top degree cannot cancel, contradicting (15). This proves (16). Since \(A/\pi A\) itself has bottom zero, any valid certificate necessarily satisfies \(\overline F(t,1)=0\); in particular it cannot have \(d=0\).

The finite set (15) can be obtained by checking \(0\le h\le D\). More economically, write \(d_j=\deg_t\overline f_j\). A candidate \(h\) must make the maximum of the finitely many affine functions \(d_j+jh\) occur at least twice. This first restricts \(h\) to the nonnegative integral slopes \((d_i-d_j)/(j-i)\), followed by the exact polynomial test in (15).

Consequently (13) supplies the [absolute-bottom hypothesis](bounded-bottom-overorder.md#exact-residual-hypothesis), with \(b=D\). Its exact finite-block conductor, reconstruction and returned-product conclusions then apply. Full \(C_2\)-finiteness and the selected arithmetic trace still do not follow from that hypothesis alone.

## A finite matrix format

The following format reduces the desired uniform certificate to finitely many formal state identities. Choose finitely many actual formal state families

\[
W_1(t)=\mathbf1,\quad W_2(t),\ldots,W_e(t)\in A[[t]]
\tag{17}
\]

and a matrix \(P(t)=(P_{ij}(t))\in M_e(R[t])\). Suppose that for every \(i\), the full relation

\[
\boxed{
Z(t)*W_i(t)-\sum_{j=1}^{e}P_{ij}(t)W_j(t)
\in O^{\mathrm{pres}}_0(A)[[t]]+\pi A[[t]]
}
\tag{18}
\]

is supplied. No independence of the \(W_i\) is required. On a bottom space, let \(\mathcal W_i=o(W_i(t))\). Equations (3) and (9) give

\[
\bigl((1+t)^hI_e-\overline P(t)\bigr)
\begin{pmatrix}\mathcal W_1\\\vdots\\\mathcal W_e\end{pmatrix}=0.
\tag{19}
\]

Multiplication by the scalar adjugate matrix and \(\mathcal W_1=I\) imply

\[
\det\bigl((1+t)^hI_e-\overline P(t)\bigr)=0.
\tag{20}
\]

Thus the characteristic polynomial \(\det(YI_e-\overline P(t))\) supplies the same scalar bottom certificate. This argument only uses the top actions in (3), so it also avoids native associativity at two.

There is a sharper degree bound in this format. If every entry of \(\overline P\) has degree at most \(B\), then

\[
\boxed{h\le B,\qquad |\mathscr H_A|\le e.}
\tag{21}
\]

Indeed, if \(h>B\), the \((1+t)^{eh}\) term in (20) has degree \(eh\). Every other determinant term uses \(r\ge1\) entries of \(\overline P\), so has degree at most \((e-r)h+rB<eh\). The determinant cannot vanish. Equivalently, a polynomial matrix whose entries have degree at most \(B\) cannot have \((1+t)^h\) as an eigenvalue when \(h>B\).

For (13) or (18) to be a **finite certificate**, its state families and witnesses must be given by finite uniform formulas: for example finite compositions of the supplied coordinate actions and state operations on specified actual states, together with finitely many generalized-circle or Hasse-relation expressions. A list of unspecified series whose coefficients are separately asserted to lie in (2) is not finite data. A finite formula may have arbitrarily many nonzero coefficients; its proof must establish the identity coefficientwise for all indices. This is the distinction between one genuine formal identity and finitely many verified coefficients.

One particularly strong potential certificate is

\[
\bigl(Z(t)-\mathbf1\bigr)^{*N}
\in O^{\mathrm{pres}}_0(A)[[t]]+\pi A[[t]]
\qquad(N\ge1),
\tag{22}
\]

with the same explicit bracketing. Since \(((1+t)^h-1)^N\) is nonzero in the domain \(k[t]\) for every \(h>0\), this would force every bottom to be zero. No such uniform nilpotence identity is claimed here. It concerns a formal zero-mode product family; ordinary nilpotence of finitely many classes in \(A/C_2(A)\), or nilpotence of a form radical under other products, is a different statement.

## Why finitely many scalar coefficient tests do not suffice

There is a precise obstruction to replacing the uniform identity by finitely many scalar coordinate relations. Suppose a finite collection of prospective relations acts on bottoms by

\[
g_i(h),\qquad
g_i(X)=\sum_{m=0}^{M}c_{i,m}\binom Xm\in k\otimes_R\operatorname{Bin}_R(X),
\tag{23}
\]

and every relation is compatible with the physical vacuum, so \(g_i(0)=0\). Choose \(s\) with \(p^s>M\). In characteristic \(p\),

\[
(1+t)^{p^s q}=(1+t^{p^s})^q
\quad(q\in\mathbb Z_{\ge0}),
\tag{24}
\]

so \(\binom{p^s q}{m}=0\) in \(k\) for \(0<m\le M\). Consequently

\[
\boxed{g_i(p^s q)=g_i(0)=0
\quad\text{for every }i\text{ and every }q\ge0.}
\tag{25}
\]

Thus no finite list of such scalar binomial tests can exclude arbitrarily large nonnegative weights. Equivalently, their common zero set contains a neighborhood of zero in \(\mathbb Z_p\). This is a statement about the information in the tests, not an assertion that every surviving candidate weight is realized by an actual module.

The polynomial and matrix criteria avoid this obstruction because each uniform formal identity simultaneously controls infinitely many coordinate coefficients. They do not replace those coefficients by a finite scalar interpolation at a chosen height.

## Remaining generic and maximal-order gap

Generic holomorphy gives the vacuum level-zero action after inverting \(\pi\). In particular every individual positive coordinate coefficient has a rational relation, and after clearing its own denominator one obtains some

\[
\pi^{a_m}E_m\in O^{\mathrm{pres}}_0(A)
\qquad(m>0),
\tag{26}
\]

with a finite exponent depending on \(m\). Neither a uniform bound on the \(a_m\) nor a primitive formal identity (13) follows. Coefficientwise localization of a formal series can kill all coefficients even when their required denominators are unbounded. Moreover, multiplying an otherwise valid formal polynomial by \(\pi\) makes its reduction zero and supplies no root bound.

The [maximal-overorder theorem](maximal-coordinate-overorder.md#actual-seed-closure-and-finite-failure) supplies a finite negative-valuation vacuum return for each inadmissible rational seed. It does not combine those separate returns into (13) or (18). Such a combination would be substantive additional multiplication information. The [mixed-primary boundary](mixed-primary-coordinate-boundary.md#remaining-mixed-requirement) also requires retaining the full nonconformal output; projecting a candidate formal identity to the vacuum Virasoro sector would change the relation being certified.

The concrete next target is therefore a primitive, uniform full-state identity of the form (13), or a finite table of uniform identities (18), derived from actual target multiplication. Its polynomial degree would immediately provide the missing absolute-bottom bound. No claim here proves that every target, every maximal coordinate order, or the previously selected hull admits such a certificate. The universal Lin–Pei proposition remains unresolved.
