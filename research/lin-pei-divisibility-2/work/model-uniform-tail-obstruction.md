# Model uniform tail obstruction

Research date: 2026-10-27, continuing from clean commit `6566892`. The [entry](../ENTRY.md) and current next step were reread. A uniform annihilator for the high-weight full \(C_2\)-quotient does not, by itself, give a finite ramified saturation algorithm. There is an actual strongly rational holomorphic lattice target and a normalized full coordinate order \(A\) for which

\[
p\bigl(A/\mathcal C_2(A)\bigr)_h=0
\quad(h>N),
\tag{1}
\]

with one fixed cutoff \(N\), but **no** normalized coordinate overorder of \(A\) becomes \(C_2\)-cofinite after any finite coefficient extension.

The proof starts with a general transfer lemma for actual products under a conserved grading. The example then uses the entire irrational rounded order as the prescribed starting order. That order is not a finite seed hull. Every finite subset has a self-dual cofinite containing model after finite ramification, so the result does not obstruct the revised task that permits replacing a finite nonconformal seed hull. It shows exactly why a scalar tail-annihilator hypothesis is insufficient for a monotone repair of an arbitrary supplied order.

## Actual mode-defect transfer

Let \(R\) be a DVR with uniformizer \(\pi\). Suppose an actual normalized full coordinate vertex order has a conserved abelian grading

\[
L=\bigoplus_{g\in G}L_g,
\qquad
(L_g)_mL_h\subseteq L_{g+h},
\tag{2}
\]

and every supplied coordinate operation preserves this grading. The vacuum and original conformal vector lie in \(L_0\). Assume only finitely many grading components occur in each finite conformal grade.

For an integer function \(f:G\to\mathbb Z\), with \(f(0)=0\), put

\[
A_f=\bigoplus_{g\in G}\pi^{f(g)}L_g,
\qquad
T_f|_{L_g}=\pi^{f(g)}\operatorname{id}_{L_g}.
\tag{3}
\]

Suppose that whenever the corresponding component pair has a nonzero mode product, its defect satisfies

\[
0\le d_f(g,h):=f(g)+f(h)-f(g+h)\le t
\tag{4}
\]

for one integer \(t\ge0\). The lower bound makes \(A_f\) mode-closed; charge-preserving coordinates give its full coordinate stability. The other order properties follow from (3), including the fixed vacuum and conformal vector.

For actual homogeneous states \(u\in L_g\), \(v\in L_h\), and every mode index \(m\),

\[
(T_fu)_m(T_fv)
=\pi^{d_f(g,h)}T_f(u_mv).
\tag{5}
\]

In particular, for \(j\ge2\),

\[
\pi^tT_f(u_{-j}v)
=\pi^{t-d_f(g,h)}(T_fu)_{-j}(T_fv)
\in\mathcal C_2(A_f).
\tag{6}
\]

Every scalar coefficient on the right is integral. Decomposing the two inputs of an arbitrary full \(C_2\)-witness into their finitely many grading components and summing (6) proves

\[
\boxed{
\pi^tT_f\bigl(\mathcal C_2(L)\bigr)
\subseteq\mathcal C_2(A_f).
}
\tag{7}
\]

This is an identity-based comparison of the literal two-input witnesses. It does not treat \(\mathcal C_2(L)\) as an ideal for every mode, and it does not saturate the relation space.

If \(L/\mathcal C_2(L)\) vanishes above conformal weight \(N\), then (7) gives

\[
\boxed{
\pi^t(A_f/\mathcal C_2(A_f))_h=0
\quad(h>N).
}
\tag{8}
\]

Consequently \(\pi^t(A_f/\mathcal C_2(A_f))\) is finite over \(R\). The cutoff is the original cutoff for \(L\); it does not depend on \(f\).

## A single carry gives a uniform bound

Let \(\lambda:G\to\mathbb R\) be additive and put \(f(g)=\lceil\lambda(g)\rceil\). The elementary ceiling identity gives

\[
\lceil\lambda(g)\rceil+\lceil\lambda(h)\rceil
-\lceil\lambda(g+h)\rceil\in\{0,1\}.
\tag{9}
\]

Thus every actual rounded order built from a cofinite graded order satisfies (8) with \(t=1\). This includes rational slopes with arbitrarily large denominator and irrational slopes. The bound is not a statement that the quotient itself is finite.

Apply this to the standard lattice order

\[
R=\mathbb Z_p,
\qquad
\Lambda=E_8^{\oplus3},
\qquad
L=\bigoplus_{\gamma\in\Lambda}\mathcal M e^\gamma.
\tag{10}
\]

The actual rational lattice VOA has a strongly rational holomorphic complex generic target. Its standard integral model has a finite full \(C_2\)-quotient by the [primitive lattice theorem](primitive-lattice-c2-model.md). Fix one cutoff \(N\) for that standard quotient.

For any primitive \(\ell:\Lambda\to\mathbb Z\) and any real \(\theta\), the actual rounded order

\[
A_\theta
=\bigoplus_{\gamma\in\Lambda}
p^{\lceil\theta\ell(\gamma)\rceil}\mathcal M e^\gamma
\tag{11}
\]

therefore satisfies

\[
\boxed{
p\bigl(A_\theta/\mathcal C_2(A_\theta)\bigr)_h=0
\quad(h>N),
\qquad
N\text{ is independent of }\theta.
}
\tag{12}
\]

This improves the two-input relative-conductor estimate for these orders by using the exact defect (9). In particular, no denominator-dependent cutoff is introduced through a ramified repair. The witnesses in (6) already live in the original order (11).

## The irrational order after arbitrary finite extension

Now fix an irrational \(\theta\), and prescribe the entire actual order \(A_\theta\). Let \(S/R\) be any finite extension DVR, with uniformizer \(\varpi\), residue field \(k_S\), and ramification index \(e\). Let

\[
B\supseteq S\otimes_R A_\theta
\tag{13}
\]

be any normalized fully coordinate-stable vertex order with finite free grades and the same generic VOA.

The base in (13) contains the full neutral Fock lattice \(\mathcal M_S\). The [neutral classification](neutral-fock-order-classification.md) therefore gives

\[
B=\bigoplus_{\gamma\in\Lambda}
\varpi^{b(\gamma)}\mathcal M_S e^\gamma,
\qquad b(0)=0.
\tag{14}
\]

The scalar costs are integral and subadditive. The [ramified irrational comparison](ramified-selector-compactness.md#an-actual-unbounded-ramification-example), using the constraints at all charges \(n\gamma\), gives

\[
B\subseteq
\bigoplus_{\gamma\in\Lambda}
\varpi^{\lceil e\theta\ell(\gamma)\rceil}\mathcal M_S e^\gamma.
\tag{15}
\]

Equivalently, \(b(\gamma)\ge\lceil e\theta\ell(\gamma)\rceil\). Since \(e\theta\) remains irrational,

\[
\boxed{
b(\gamma)+b(-\gamma)\ge1
\quad\text{if }\ell(\gamma)\ne0.
}
\tag{16}
\]

For \(\ell(\gamma)=0\), the sum is at least zero. Thus every opposite-charge product with zero valuation has charge in \(\ker\ell\). This statement applies to **every** containing order (13), including those smaller than the largest rounded competitor in (15).

## A divided-power quotient for every containing order

Let \(\Gamma_{k_S}(x)\) be the divided-power algebra, graded by \(\deg x^{[m]}=m\). On the unchanged neutral Fock lattice, define

\[
\sigma\bigl(h_m(\alpha)\bigr)
=\ell(\alpha)^m x^{[m]},
\qquad
S_\alpha(t)=\sum_{m\ge0}h_m(\alpha)t^m.
\tag{17}
\]

Reduce \(\ell(\alpha)\) in \(k_S\). Extend \(\sigma\) to \(B/\varpi B\) by sending every nonzero charge component to zero. The symmetric-function addition identity makes (17) a well-defined algebra map on the ordinary neutral Fock algebra.

We check the entire actual full \(C_2\)-span. Inputs with nonzero total charge have zero image. For opposite charges \(\gamma,-\gamma\), the neutral output has the scalar factor \(\varpi^{b(\gamma)+b(-\gamma)}\). If this exponent is positive, its reduction is zero. If it is zero, (16) forces \(\ell(\gamma)=0\), and hence

\[
\sigma(S_\gamma(z))=1.
\tag{18}
\]

For such inputs, use the [exact integral Schur Wick formula](wild-rational-charge-order.md#the-full-negative-product-relation). After applying \(\sigma\), every neutral creation ratio satisfies

\[
\sigma\bigl(S_\alpha(z+t)S_{-\alpha}(z)\bigr)
=\sigma(S_\alpha(t)),
\tag{19}
\]

while (18) removes the charged creation factor. The remaining scalar contraction factors have only nonpositive powers of \(z\); the charged prefactor is \(z^{-(\gamma,\gamma)}\). Thus no coefficient of \(z^{j-1}\), \(j\ge2\), survives. This proves that every actual \((-j)\)-product maps to zero. The constant coefficient is the product of the two symbols for neutral inputs, and is zero for nonzero opposite charges by positive definiteness. Therefore the descended map is a unital graded algebra map on the full quotient.

Choose \(\rho\in\Lambda\) with \(\ell(\rho)=1\). The states \(h_m(\rho)\in\mathcal M_S\subseteq B\) map to \(x^{[m]}\), so the map is surjective:

\[
\boxed{
\bigl(B/\mathcal C_2(B)\bigr)\otimes_S k_S
\twoheadrightarrow\Gamma_{k_S}(x)
\quad\text{for every finite }S/R\text{ and every }B\text{ in (13).}
}
\tag{20}
\]

Consequently no such \(B\) is \(C_2\)-cofinite. This is stronger than noncofiniteness of a selected optimum: it excludes every monotone containing repair after every finite extension.

For the original \(A_\theta\), combine (12) and (20). For every integer \(m>N\), the class of \(h_m(\rho)\) is nonzero, is killed by \(p\), and has nonzero image \(x^{[m]}\). Thus the uniform tail bound is exact on an infinite family of actual states. The failure is not explained by a hidden growth of the scalar torsion exponent or of the standard cutoff.

## Scope for a finite certificate

The example has generic finite strong generation, generic \(C_2\)-finiteness, full coordinate stability, finite free actual grades, and the uniform bound (12). These premises do not yield a finite ramified **overorder** with finite full \(C_2\). A proposed saturation procedure based only on these premises would contradict (20).

This does not contradict a finite-seed construction. The [finite-part repair](ramified-selector-compactness.md#every-finite-part-admits-finite-ramified-repair) gives, for every finite \(X\subset A_\theta\), a rational slope \(a/q\) satisfying all its finitely many coefficient inequalities. After adjoining \(\varpi\) with \(\varpi^q=p\), the additive-character order

\[
C_X
=\bigoplus_{\gamma\in\Lambda}
\varpi^{a\ell(\gamma)}\mathcal M_S e^\gamma
\tag{21}
\]

contains the full mode and coordinate hull of \(X\), preserves \(\mathbf1,\omega\), and is isomorphic to the standard self-dual cofinite lattice order. Thus the entire prescribed \(A_\theta\) is not a finite seed hull. The distinction is essential to the obstruction, and permission to replace or shrink a finite nonconformal seed hull remains available.

A constructive use of a scalar tail bound needs additional state-level information. In (6), that information is the exact defect of each pair of actual input states. More generally, unit division requires actual relation witnesses whose inputs belong to the proposed new order, together with all-mode and full coordinate closure of that order. The scalar equation \(\pi^tQ_h=0\) supplies neither assertion. The full \(\mathcal C_2\)-span is not generally an ideal for positive modes, so its ordinary module saturation cannot be declared a vertex order.

An unchanged cofinite conformal base with suitable integral module and product data does supply a positive [cofinite extension mechanism](cofinite-coordinate-module.md); a finite lifted relation certificate can supply a unit witness for its specified source. Those are additional actual inputs. No such base, finite all-height lifted carrier, total extension-degree bound, or obstruction for every finite seed hull is derived from the scalar tail-annihilator hypothesis here.
