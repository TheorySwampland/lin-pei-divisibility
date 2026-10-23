# The socle vacuum channel and its first descendant

**Continuation update, 2026-10-24.** The [socle-bosonization argument](socle-bosonization.md), combined with the established spectral-flow obstruction, now proves [CFT type of every standing holomorphic completion and its étale subextension](holomorphic-completion-cft.md). This supersedes the completion-vacuum gap mentioned below. The earlier calculations retain their stated scope; the new author proof has not received independent review, and Lin–Pei divisibility remains unresolved.

Research date: 2026-10-23. This continuation from commit 9e0a74f reread the [entry](../ENTRY.md). It develops the forced split low-mode vacuum vector from [relative Zhu separation](relative-zhu-vacuum-separation.md) using actual module descendants and actual projected intertwining products. The new deductions are an even primary vacuum-channel coefficient, an exact cancellation identity for its self-pairing, and a degree-one quotient which must survive in a nonvacuum base module. These are author derivations, without an additional review pass.

## Setup

Let \(U\subset H\) be the conformal inclusion from the completion route. The base \(U\) is strongly rational and of CFT type. The extension \(H\) is simple, regular, self-contragredient, nonnegative and holomorphic, with \(U\) occurring once. Write

\[
H=U\oplus\mathcal W,\qquad P_U:H\longrightarrow U,
\]

where \(\mathcal W\) is the sum of the nonvacuum \(U\)-isotypic components. This is an orthogonal decomposition for the invariant symmetric form \(\beta\), normalized by \(\beta(1,1)=1\). On

\[
B=H_0,\qquad W=\mathcal W_0,\qquad
\lambda(a)=\beta(1,a),
\]

one has \(P_U(a)=\lambda(a)1\). Assume \(\dim B>1\). Let \(\mathfrak m=\operatorname{rad}B\), let \(\eta:B\to\mathbb C\) be the residue character, and let \(s\) be the socle vector characterized by

\[
\beta(s,a)=\eta(a).
\tag{1}
\]

Then

\[
s^2=0,\quad \lambda(s)=1,\quad
w=s-1\in W,\quad
w^2=-1-2w,\quad
\eta(w)=-1,\quad \beta(w,w)=-1.
\tag{2}
\]

The accepted low-mode theorem and its adjoint argument give

\[
o(U_1\oplus U_2)s=o(U_1\oplus U_2)w=0.
\tag{3}
\]

All weight-zero states are Virasoro primary. Their nonnegative mutual products vanish by grading, so their modes mutually commute.

## The first vacuum-channel coefficient

Define actual states

\[
y_r=s_{-r-1}s\in H_r,\qquad
c_r=P_Uy_r\in U_r
\quad(r\ge0),
\tag{4}
\]

and write \(C(z)=\sum_{r\ge0}c_rz^r=P_UY(s,z)s\). These coefficients are the \(U\)-vacuum channel of the extension's actual intertwining product.

For \(f\in U_r\), invariance and skew symmetry give

\[
\begin{aligned}
\beta_U(c_r,f)
&=\beta(s,s_{r-1}f)\\
&=(-1)^r\beta(s,o(f)s)\\
&=(-1)^r\eta(o(f)s).
\end{aligned}
\tag{5}
\]

In the skew-symmetry step, the terms containing \(T^j f_{r-1+j}s\) for \(j>0\) vanish because \(f_{r-1+j}s\) has weight \(-j\). Here \(T=L_{-1}\).

Equation (2) gives \(c_0=0\), and (3), (5), and the nondegeneracy of the form on \(U_r\) give

\[
c_1=c_2=0.
\tag{6}
\]

Some \(c_r\) is nonzero. Indeed, the vacuum central idempotent of the semisimple Zhu algebra \(A(U)\) acts on \(B\) as \(P_U\). Choose a finite sum of homogeneous \(U\)-states representing it. Then

\[
\beta(s,P_Us)=\beta(s,1)=1.
\tag{7}
\]

Its weight-zero contribution is zero because \(\beta(s,s)=0\). Therefore (5) detects a nonzero positive-weight coefficient.

Let

\[
d=\min\{r:c_r\ne0\}.
\tag{8}
\]

The Virasoro Ward identity for the primary state \(s\) of weight zero gives

\[
L_m c_r=(r-m)c_{r-m}\qquad(m>0),
\tag{9}
\]

where a coefficient with negative index is zero. Thus

\[
L_m c_d=0\qquad(m>0).
\tag{10}
\]

Skew symmetry gives \(C(z)=e^{zT}C(-z)\). Its first nonzero coefficient therefore satisfies \(c_d=(-1)^d c_d\), so \(d\) is even. Finally, every \(x\in U_1\) has \(x_0s=0\). Since \(x_0\) is a derivation and commutes with \(P_U\),

\[
x_0c_d=0.
\tag{11}
\]

Consequently:

**Vacuum-channel theorem.** A non-CFT completion forces a nonzero \(U_1\)-singlet Virasoro-primary state

\[
\boxed{c_d\in U_d,\qquad d\ge4\text{ even}.}
\tag{12}
\]

It is the first nonconstant term in

\[
P_UY(w,z)w=-1+C(z).
\tag{13}
\]

Thus the relation \(w^2=-1-2w\) fixes the constant term but permits a delayed, nonconstant vacuum channel.

## A primary state can detect the socle

The canonical \(c_d\) need not itself be a detector: equation (5) gives

\[
\eta(o(c_d)s)=\beta_U(c_d,c_d),
\tag{14}
\]

and this complex bilinear self-pairing can vanish.

In the present problem \(c=24n>1\). At this central charge, the form on each Virasoro-primary subspace of the CFT-type base \(U\) is nondegenerate. Here is a purely representation-theoretic justification, which does not equip the VOA with a positive Hermitian form.

The [Kac determinant formula, in Kytölä–Ridout, §2, equations (2.11)–(2.12)](https://arxiv.org/html/0905.0108v2#S2), parametrizes its roots by

\[
c=13-6(t+t^{-1}),\qquad
h_{r,s}
=\frac{r^2-1}{4}t-\frac{rs-1}{2}
+\frac{s^2-1}{4}t^{-1}.
\tag{15}
\]

For \(1<c<25\), take \(t\) on the unit circle. A root is real only when \(r=s\), in which case it is nonpositive. For \(c\ge25\), take \(t=-a<0\); then

\[
h_{r,s}
=-\frac{(ra+s)^2-(a+1)^2}{4a}\le0.
\tag{16}
\]

Thus every positive real highest-weight Verma module has nondegenerate Shapovalov form. The vacuum module after killing \(L_{-1}1\) is also irreducible. Starting with that nondegenerate vacuum submodule of \(U\), take its orthogonal complement. Its least nonzero grade consists of primary vectors with nondegenerate pairing. Their irreducible Verma modules split off orthogonally. Repeating grade by grade proves the claim.

It follows that one can choose a Virasoro-primary \(f\in U_d\) with

\[
\beta_U(c_d,f)\ne0,
\qquad
\boxed{\eta(o(f)s)\ne0.}
\tag{17}
\]

For any semisimple \(\mathfrak g\subseteq U_1\), one may also choose \(f\in U_d^{\mathfrak g}\): the primary subspace is a finite-dimensional \(\mathfrak g\)-module, and exactness of invariants allows a dual vector in its trivial isotypic component. The canonical \(c_d\) is a singlet for the entire \(U_1\) without an additional reductivity argument.

## What four-point crossing cancels

The vanishing four-socle sphere function yields an exact cancellation at every intermediate grade. For \(r\ge1\), the adjoint identity for the weight-zero primary \(s\), commutativity of its modes, and grading give

\[
\begin{aligned}
\beta(y_r,y_r)
&=\beta(s,s_{r-1}s_{-r-1}s)\\
&=\beta(s,s_{-r-1}s_{r-1}s)=0.
\end{aligned}
\tag{18}
\]

The case \(r=0\) follows from \(y_0=s^2=0\). Put

\[
v_r=(1-P_U)y_r\in\mathcal W_r.
\tag{19}
\]

Orthogonality of the actual \(U\)-module decomposition gives

\[
\boxed{
\beta_U(c_r,c_r)+\beta_{\mathcal W}(v_r,v_r)=0.
}
\tag{20}
\]

Decomposing \(\mathcal W\) further into irreducible \(U\)-modules rewrites the second term as the sum of the nonvacuum intermediate-channel contractions, paired with their contragredient channels and multiplicity pairings. These are bilinear contractions, not sums of nonnegative norms.

In particular, crossing supplies neither \(\beta_U(c_d,c_d)\ne0\) nor a contradiction if this self-pairing is nonzero. The first possibility is compatible with a nonzero isotropic \(c_d\). In the second, equation (20) specifies its exact cancellation by the nonvacuum sector. The nonzero pairing (17) is available with a suitable additional primary insertion; it does not turn the four-socle amplitude into a positive quantity.

## The degree-one obstruction in a nonvacuum module

Let \(M\not\cong U\) be a simple \(U\)-module of lowest weight zero, with \(T_0=M_0\). Then

\[
T:T_0\hookrightarrow M_1,\qquad
L_1:M_1\twoheadrightarrow T_0.
\tag{21}
\]

For the first assertion, suppose \(Tt=0\). Upper truncation and

\[
[T,u_m]=-m u_{m-1}
\]

imply successively that \(u_mt=0\) for every \(u\in U\) and every \(m\ge0\). Hence \(t\) is vacuum-like, and \(u\mapsto u_{-1}t\) is a \(U\)-module map \(U\to M\). Simplicity and \(M\not\cong U\) force \(t=0\). Applying this also to the contragredient module \(M'\), and using \(T^\dagger=L_1\), proves surjectivity in (21).

Define the subspace of low descendants

\[
C_M
=\sum_{a\in U_1}a_{-1}T_0
+\sum_{f\in U_2}f_0T_0
\subseteq M_1,
\tag{22}
\]

and the low zero-mode image

\[
I_M
=\sum_{a\in U_1}a_0T_0
+\sum_{f\in U_2}f_1T_0
\subseteq T_0.
\tag{23}
\]

The actual Ward identities are

\[
L_1(a_{-1}t)=a_0t,\qquad
L_1(f_0t)=2f_1t+(L_1f)_0t.
\tag{24}
\]

As \(L_1f\in U_1\), they imply \(L_1C_M=I_M\), and hence the exact sequence

\[
0\longrightarrow
\frac{\ker L_1}{\ker L_1\cap C_M}
\longrightarrow
\frac{M_1}{C_M}
\overset{L_1}{\longrightarrow}
\frac{T_0}{I_M}
\longrightarrow0.
\tag{25}
\]

Let \(K_{M'}\subseteq M'_0\) be the common kernel of \(o(U_1\oplus U_2)\). The low adjoints remain low, so \((I_M)^\perp=K_{M'}\). Therefore

\[
T(K_{M'})
=T(M'_0)\cap C_M^\perp
\hookrightarrow(M_1/C_M)^*,
\tag{26}
\]

canonically and injectively. In particular,

\[
\dim(M_1/C_M)\ge\dim K_{M'}.
\tag{27}
\]

Also \(L_1T(T_0)=0\), so (21) implies

\[
\dim M_1\ge2\dim M_0.
\tag{28}
\]

For the extension, apply the same construction to the self-contragredient nonvacuum summand \(\mathcal W\), with \(C_{\mathcal W}\) generated from \(W=\mathcal W_0\). The forced vector \(w\) satisfies

\[
0\ne Tw\in C_{\mathcal W}\cap C_{\mathcal W}^{\perp}.
\tag{29}
\]

Membership in \(C_{\mathcal W}\) uses \(\omega_0=T\), and orthogonality follows from (3) and (24). Surjectivity gives an actual \(h\in\mathcal W_1\) with

\[
L_1h=w.
\tag{30}
\]

Then

\[
\beta(Tw,h)=\beta(w,w)=-1,
\qquad h\notin C_{\mathcal W}.
\tag{31}
\]

Thus the low-vacuum summand forces an additional degree-one direction outside all low descendants. A sufficient extra hypothesis excluding it is \(M_1=C_M\) for every relevant nonvacuum zero-weight module. In the self-contragredient extension sector, nondegeneracy of the form restricted to \(C_{\mathcal W}\) is another sufficient hypothesis. Neither hypothesis has been derived from regularity alone.

## The current obtained from this descendant

Equation (30) also fixes the action of an actual current on the socle. For any \(a\in H_1\), invariance gives on \(B\)

\[
\beta(a_0b,c)+\beta(b,a_0c)
=-\beta(b,(L_1a)c).
\tag{32}
\]

The derivation \(a_0\) preserves the local-algebra residue, so \(\eta(a_0c)=0\). Pairing (32) with \(b=s\) yields

\[
a_0s=-\eta(L_1a)s.
\tag{33}
\]

In particular the choice (30) satisfies

\[
\boxed{L_1h=s-1,\qquad h_0s=s.}
\tag{34}
\]

This is an actual-state refinement of the low-mode splitting, not a zero-mode shadow. Its spectral limitation remains: (34) does not show that \(h_0\) has real spectrum on all of \(H\), nor that its semisimple part is represented by a current. Those are the separate issues in the [higher-detector current](higher-detector-current.md) and [finite-current compression](finite-current-compression.md) routes.

The relative calculation therefore sharpens the surviving alternative to an even primary singlet vacuum channel together with a necessary extra degree-one module direction. The actual crossing identity identifies the cancellation explicitly; it does not eliminate that alternative without a further analytic or representation-theoretic input.
