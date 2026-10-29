# Asymmetric Möbius return

Research date: 2026-10-28. The full [entry](../ENTRY.md) was reread for the fourteenth batch. This note studies the actual asymmetric composite of the two-\(M_8\) elliptic map with a single \(M_8\) zero mode. It is a new author derivation awaiting review, using the original [Möbius completion](virasoro-completed-intertwiner.md) and [charged elliptic source](charged-elliptic-index.md). It does not identify the asymmetric density with the different closed Möbius three-field density.

## Original source

Retain \(c_C=24n-1\), the positive actual modules \(M_1,M_5\), and their original contragredient pairings with \(M_{11},M_7\). Put

\[
T=L_{-1},\qquad E_+=L_1,\qquad
P_i(p)=\ker E_+\cap M_i[p],\qquad
s_{p,k}=k!(2p)_k.
\tag{1}
\]

The actual direct decomposition is \(M_i[g]=\bigoplus_{p+k=g}T^kP_i(p)\), and its descendant Gram block is \(s_{p,k}G_{i,p}\), with the original primary Gram matrix \(G_{i,p}\). No integral splitting or unit Gram matrix is assumed.

Choose actual primary ground states \(u,v,w\in M_8[d]\), where \(d\ge4/3\) and \(d\equiv1/3\pmod1\). The already defined elliptic map is

\[
S=\mathscr S_{u,v}:M_1\longrightarrow M_5,
\qquad [T,S]=[E_+,S]=[L_0,S]=0.
\tag{2}
\]

Its restriction to the primary space is \(S_p:P_1(p)\to P_5(p)\); its restriction to every descendant string is \(T^kS_p\). The asymmetric single-field return is the actual coefficient

\[
B=B_w=w_{d-1}:M_5\longrightarrow M_1.
\tag{3}
\]

It is generally not Möbius linear. Its primary coupling is \(\psi_p=\Pi_{1,p}B|_{P_5(p)}\), and \(\widehat B\) denotes its original nonlocal completion, extending \(\psi_p\) unchanged along every primary string.

## Completion is exact for this product

For an arbitrary grade-preserving map \(F\), let \(\mathcal C(F)\) denote the same primary-string completion. Since \(S\) commutes with the original primary projectors and preserves each primary space,

\[
\boxed{\mathcal C(BS)=\widehat B S,\qquad
\mathcal C(SB)=S\widehat B.}
\tag{4}
\]

Indeed, on \(P_1(p)\), the defining primary coupling is \(\Pi_{1,p}BS_p=\psi_pS_p\). On \(P_5(p)\), use \(\Pi_{5,p}S=S\Pi_{1,p}\) to obtain \(S_p\psi_p\). Extending these two identities along the original strings proves (4). The lower-primary product correction appearing when both factors are local zero modes is identically absent here. This is an exact statement, not a claim that the uncompleted operator equals its completion.

The original trace still records the descendant response of \(B\). On the first descendant of a primary of weight \(p\), its diagonal string block is

\[
\frac{\Pi_{1,p}E_+BT}{2p}
=\left(1+\frac{d(d-1)}{2p}\right)\psi_p.
\tag{5}
\]

Thus \(\operatorname{Tr}(BS)\) need not equal \(\operatorname{Tr}(\widehat B S)\). The full finite lower-mode formula and the exact trace comparison are derived below.

All elliptic Hodge scales, quantum phases, physical lattice shifts, and original primary inverse Gram matrices are inherited unchanged from (2). The integral carrier and physical cubic return are separate comparisons; no integrality or original-index cancellation follows from (4) alone.

## The complete finite lower-mode matrix

Fix an outer grade \(g\). For source and target primary weights \(p,q\), put \(k=g-p\), \(\ell=g-q\), retaining only nonnegative integers. Define the actual primary coupling of the relevant shifted mode by

\[
\psi_{q,p}=\Pi_{1,q}\,w_{d-1+p-q}\big|_{P_5(p)}:
P_5(p)\longrightarrow P_1(q).
\tag{6}
\]

The exact matrix of \(B\) between the two original descendant strings is

\[
B\big|_{T^kP_5(p)}
=\sum_{q+\ell=g}T^\ell
\,C_{p,q}(k,\ell)\,\psi_{q,p},
\tag{7}
\]

where the notation on the right identifies the input \(T^ka\) with \(a\), and

\[
\boxed{
C_{p,q}(k,\ell)
=\frac1{\ell!(2q)_\ell}
\sum_{j=\max(0,\ell-k)}^\ell
\binom\ell j
(d-1)_{\underline j}
k_{\underline{\ell-j}}
(2p+k-\ell+j)_{\ell-j}
(d-1+j)_{\underline{k-\ell+j}}.
}
\tag{8}
\]

Here \((a)_r\) is rising and \((a)_{\underline r}\) is falling. Every denominator in (8) is the original descendant Gram factor from (1). To prove (8), use the exact coefficient extraction

\[
\frac1{s_{q,\ell}}\Pi_{1,q}E_+^\ell B T^k\big|_{P_5(p)}.
\]

The original quasiprimary Ward identities, obtained from [Huang–Lepowsky–Zhang, (3.34)–(3.35)](https://arxiv.org/html/1012.4196), give

\[
E_+^\ell B
=\sum_{j=0}^\ell\binom\ell j
(d-1)_{\underline j}
w_{d-1+j}E_+^{\ell-j},
\]

\[
E_+^rT^k a=k_{\underline r}(2p+k-r)_rT^{k-r}a,
\qquad
\Pi_{1,q}w_aT^m=(a)_{\underline m}\Pi_{1,q}w_{a-m}.
\tag{9}
\]

In the last identity all terms with a leftmost creator are killed by the actual primary projector. Substituting (9) gives (8), and every surviving shifted mode has index \(d-1+p-q\). Thus (7) retains the complete finite collection of lower and higher primary returns at that outer grade; no such channel is declared zero merely from \(C[1]=0\).

Since \(S\) preserves primary strings, the complete matrix of \(BS\) is obtained by replacing \(\psi_{q,p}\) in (7) with \(\psi_{q,p}S_p\). The complete matrix of \(SB\) replaces it with \(S_q\psi_{q,p}\). Their completions retain only \(\psi_{p,p}S_p\) or \(S_p\psi_{p,p}\) as the primary coupling and extend it without further string weight. The internal intertwiner expansion inside \(S_p\) is kept intact: (7) does not apply the elliptic evaluator to separate Möbius blocks of that internal expansion.

## Exact descendant trace transfer

For the diagonal string block \(q=p\), \(\ell=k\), formula (8) simplifies to

\[
\boxed{
f_{p,d}(k)=C_{p,p}(k,k)
=\sum_{j=0}^k\binom kj
\frac{(d)_j(d-1)_{\underline j}}{j!(2p)_j}
={}_3F_2\!\left(\begin{matrix}-k,d,1-d\\2p,1\end{matrix};1\right).
}
\tag{10}
\]

The [hypergeometric series](https://dlmf.nist.gov/16.2.E1) is terminating; (10) is an exact finite identity. A second derivation retains the original three-point pairing directly. For primary vectors \(a\in P_5(p)\), \(b'\in P_{11}(p)\), Möbius covariance gives

\[
\langle e^{xT}b',\mathcal Y_{8,5}^{1}(w,1)e^{yT}a\rangle
=(1-x)^{-d}(1-y)^{-d}(1-xy)^{d-2p}
\langle b',Ba\rangle.
\]

Extracting \(x^ky^k\) and dividing by the original \(k!(2p)_k\) gives the equivalent finite formula

\[
f_{p,d}(k)=\frac{k!}{(2p)_k}
\sum_{j=0}^k\frac{(2p-d)_j}{j!}
\left(\frac{(d)_{k-j}}{(k-j)!}\right)^2.
\]

In particular,

\[
f_{p,d}(0)=1,\qquad
f_{p,d}(1)=1+\frac{d(d-1)}{2p},
\]

\[
f_{p,d}(2)=1+\frac{2d(d-1)}{2p}
+\frac{d(d+1)(d-1)(d-2)}{2(2p)(2p+1)}.
\tag{11}
\]

All off-diagonal primary-string blocks of (7) remain in the operator, but their ordinary finite trace is zero. Put

\[
\tau_p=\operatorname{Tr}_{P_1(p)}(\psi_pS_p)
=\operatorname{Tr}_{P_5(p)}(S_p\psi_p),
\tag{12}
\]

with the original primary caps implicit in either trace. Then the full original trace and the completed trace are exactly

\[
\boxed{
\begin{aligned}
\operatorname{Tr}_{M_1[g]}(BS)
&=\sum_{p+k=g}f_{p,d}(k)\tau_p
=\operatorname{Tr}_{M_5[g]}(SB),\\
\operatorname{Tr}_{M_1[g]}(\widehat B S)
&=\sum_{p+k=g}\tau_p
=\operatorname{Tr}_{M_5[g]}(S\widehat B).
\end{aligned}}
\tag{13}
\]

Consequently

\[
\boxed{
\operatorname{Tr}_{M_1[g]}((B-\widehat B)S)
=\operatorname{Tr}_{M_5[g]}(S(B-\widehat B))
=\sum_{p+k=g}(f_{p,d}(k)-1)\tau_p.
}
\tag{14}
\]

The correction is not generally zero at either endpoint. Its complete supertrace is identically zero. This distinction is necessary when a source relation is stated for only one of the two original traces.

At the original selected grade \(g=E=n-1/24\), the first lower-grade correction is

\[
\frac{d(d-1)}{2(E-1)}\tau_{E-1},
\tag{15}
\]

when that primary space is present. For \(d=4/3\), this is

\[
\frac{16}{3(24n-25)}\tau_{E-1}.
\tag{16}
\]

Every further primary weight \(E-k\) contributes the term in (14); there is no omission of its descendant return.

An optional generating-series expression makes the same transfer explicit without truncating the selected grade. As a formal series,

\[
\sum_{k\ge0}f_{p,d}(k)q^k
=\frac1{1-q}\,
{}_2F_1\!\left(d,1-d;2p;-\frac q{1-q}\right).
\tag{17}
\]

It follows directly from \(\sum_{k\ge j}\binom kjq^k=q^j/(1-q)^{j+1}\). The original trace therefore weights each primary coefficient by (17), whereas the completed trace weights it by \((1-q)^{-1}\). Equation (17) does not replace the full VOA trace by a scalar modular function.

## The exact scalar cost at three

For the actual weight classes \(p\equiv-1/24\) and \(d\equiv1/3\pmod1\), every factor of \((d)_j\), \((d-1)_{\underline j}\), and \((2p)_j\) has three-adic valuation \(-1\). Thus

\[
v_3\!\left(\frac{(d)_j(d-1)_{\underline j}}{j!(2p)_j}\right)
=-j-v_3(j!).
\tag{18}
\]

In (10), the term \(j=k\) is uniquely of least valuation. For \(j<k\), the valuation difference from that term is

\[
v_3\binom kj+(k-j)+v_3(k!)-v_3(j!)>0.
\]

Hence the complete universal diagonal scalar, not only one summand, has

\[
\boxed{
v_3(f_{p,d}(k))=v_3(f_{p,d}(k)-1)
=-k-v_3(k!)\quad(k\ge1).
}
\tag{19}
\]

This does not assign a valuation to \(\tau_p\), either original trace, or any physical cubic aggregate. The original primary inverse Gram matrices and actual coupling matrices remain, and the complete scalar trace can cancel between its terms. The primary decomposition itself is not assumed integral. In particular, (19) is not a proof that an original integral map has become nonintegral.

## An actual homotopy on the original index

For a fixed triple \((u,v,w)\) at grade \(g\), use the actual two-term complex

\[
\mathsf C_g=[M_1[g]\xrightarrow{S}M_5[g]].
\tag{20}
\]

The original \(B\) and its completion are both degree-minus-one linear maps on this same complex. Their literal homotopy equations are

\[
dB+Bd=\operatorname{diag}(BS,SB),\qquad
d\widehat B+\widehat Bd
=\operatorname{diag}(\widehat B S,S\widehat B).
\tag{21}
\]

Subtracting gives a homotopy for the entire difference. Its supertrace vanishes, as calculated term by term in (14). No symmetric-square parameter carrier is added to (20), and its Euler characteristic is exactly

\[
\chi(\mathsf C_E)=\dim M_1[E]-\dim M_5[E]\equiv D\pmod3.
\tag{22}
\]

For any proposed common scalar \(\lambda\), set

\[
N_1=\lambda1-BS,\qquad N_5=\lambda1-SB.
\]

Then

\[
\boxed{\lambda\chi(\mathsf C_E)
=\operatorname{Tr}N_1-\operatorname{Tr}N_5.}
\tag{23}
\]

Replacing \(B\) by \(\widehat B\) leaves the complete right side unchanged, by (14). Therefore completion introduces no new defect into the selected supertrace. It also does not annihilate that defect: a three-unit integral \(\lambda\), the required integral physical carrier, and an actual modulo-three trace relation for the complete \(N_1,N_5\) still have to be proved.

Every formula is multilinear in \((u,v,w)\). Therefore the same conclusions hold after any fixed original cubic coefficient contraction, including a cubic tensor transported through the original charged coevaluations. In particular, the two endpoint trace corrections still cancel after that full contraction; no unit normalization or inverse of the cubic form is needed for this statement.

## Retained distinction from the closed cubic density

The asymmetric original density contains \((z_1-z_2)^{2d-2}z_3^{d-1}\), not the translation-invariant factor \(\prod_{i<j}(z_i-z_j)^{d-1}\). The completion in (4) is expressed by the actual outer projectors, all shifted modes in (7), and the descendant Gram factors. Möbius linearity of the resulting operator does not identify those projector-dependent coefficients with the separate closed three-field density. Its vanishing through \(C[1]=0\) cannot be applied here without an additional comparison.

The result is an exact positive composition theorem (4), the complete finite lower-mode formula (7)–(10), and a full original-versus-completed trace comparison (13)–(14). The original selected index is retained in (20)–(23). No universal scalar inverse, integral nullhomotopy, ternary divisibility proof, or eligible counterexample is obtained.
