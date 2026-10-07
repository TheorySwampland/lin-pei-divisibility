# Centered BRST product and current obstruction

Status: proved; author readback and root's sole independent whole-proof review **PASS**. The note is frozen. The full [entry](../ENTRY.md) and [fixed problem](../input/problem.md) govern this bounded test. The [background-charge construction](background-charge-brst.md) is reused without repeating its quartet proof.

The actual Lian–Zuckerman product and bracket on the centered physical space see only the original weight-one currents. In particular, if \(V_1=0\), both operations on two centered physical classes vanish. The centered relative pairing is nondegenerate and symmetric; it does not supply an alternating form.

## Convention and result

Keep the hyperbolic lattice, background charge and differential from the frozen construction:
\[
U=\mathbb Ze\oplus\mathbb Zf,\qquad
(e,f)=1,\qquad
a=e+(n-1)f,\qquad
\mathfrak h=U\otimes\mathbb C.
\tag{1}
\]
In this note a superscript \(p\) is the actual ghost number. The centered degree of the earlier note is \(j=p-1\). Write \(R^p_\lambda\) and \(H^p_\lambda\) for relative and absolute cohomology. All representatives below have total conformal weight zero.

The frozen concentration theorem gives
\[
P:=R^1_a\cong V_n,\qquad
R^p_a=0\ (p\ne1),\qquad
H^1_a\cong P,\qquad
b_0:H^2_a\xrightarrow{\sim}P.
\tag{2}
\]
The last two assertions follow from the absolute-to-relative sequence; they do not claim that multiplication by \(c_0\) is a chain map.

The endpoint identifications proved below make the centered operations satisfy
\[
P\cdot P\subset
\{[c_0B_{2a}(v,0)]:v\in V_1\}\subset H^2_{2a},
\qquad
\{P,P\}\subset
\{[B_{2a}(v,0)]:v\in V_1\}\subset R^1_{2a}.
\tag{3}
\]
Thus both products are zero when \(V_1=0\). Products add the original momenta: neither operation in (3) is an internal product on \(P\).

## Operation and relative condition

Put \(\Delta=b_0\). For ghost-homogeneous states, the actual operations and BV identity are
\[
\begin{aligned}
x\cdot y&=\operatorname{Res}_z z^{-1}Y(x,z)y,\\
\{x,y\}&=(-1)^{p}\operatorname{Res}_zY(b_{-1}x,z)y,\\
(-1)^p\{x,y\}
&=\Delta(x\cdot y)-(\Delta x)\cdot y-(-1)^p x\cdot\Delta y,
\qquad p=\operatorname{gh}(x).
\end{aligned}
\tag{4}
\]
These are [Lian–Zuckerman, Section 2, equation (2.11), Lemma 2.1 and Theorem 2.2](https://arxiv.org/html/hep-th/9211072#S2). Their proof uses actual local fields and applies to this central-charge-26 matter system. The product is associative and graded commutative on absolute cohomology. The bracket preserves relative cohomology, but the product need not: for relative ghost-one classes,
\[
\Delta(x\cdot y)=-\{x,y\}.
\tag{5}
\]
Both operations are alternating on ghost-one inputs. Replacing the grading label by \(j=p-1\) does not change their ghost parity.

## Exceptional endpoint complex

At \(\lambda=0,2a\), the auxiliary ground weight is zero and the available oscillator level is one. Let \(|0\rangle_{\rm gh}\) have ghost number zero, and suppress tensor symbols. Define
\[
\begin{aligned}
A_\lambda&=e^\lambda|0\rangle_{\rm gh},\\
B_\lambda(v,u)&=c_1\bigl(v\,e^\lambda+u(-1)e^\lambda\bigr),
&&v\in V_1,\quad u\in\mathfrak h,\\
C_\lambda&=c_{-1}c_1e^\lambda.
\end{aligned}
\tag{6}
\]
These have ghost numbers \(0,1,2\), respectively, and exhaust the relative complex at either endpoint. Direct Virasoro and ghost action gives
\[
QA_\lambda=B_\lambda(0,\lambda),\qquad
QB_\lambda(v,u)=(\lambda-2a,u)C_\lambda,\qquad
QC_\lambda=0.
\tag{7}
\]
Here \(L(-1)e^\lambda=\lambda(-1)e^\lambda\), \(L^a(1)u(-1)e^\lambda=(\lambda-2a,u)e^\lambda\), and \(L(1)V_1=0\).

The absolute complex also contains \(c_0\) times these states. The decomposition \(Q=c_0L_0-b_0M+\widehat Q\), with \(M=\sum_{m\ne0}m c_{-m}c_m\), gives
\[
Q(c_0A_\lambda)=-2C_\lambda-c_0B_\lambda(0,\lambda),
\qquad
Q(c_0B_\lambda(v,u))=-(\lambda-2a,u)c_0C_\lambda.
\tag{8}
\]
The ghost convention and this decomposition agree with [Bautista–Erbin–Kudrna, equations (2.33), (2.38)–(2.42) and (3.17)–(3.18)](https://arxiv.org/html/2002.01722). Only their algebraic identities are used, not their transverse unitarity assumption.

Equations (7)–(8) yield the following complete tables; unlisted groups vanish.

| Momentum | \(R^0\) | \(R^1\) | \(R^2\) |
|---|---|---|---|
| \(0\) | \(\mathbb C\) | \(V_1\oplus a^\perp\) | \(0\) |
| \(2a\) | \(0\) | \(V_1\oplus\mathfrak h/\mathbb Ca\) | \(\mathbb C\) |

| Momentum | \(H^0\) | \(H^1\) | \(H^2\) | \(H^3\) |
|---|---|---|---|---|
| \(0\) | \(\mathbb C\) | \(V_1\oplus\mathfrak h\) | \(V_1\oplus a^\perp\) | \(0\) |
| \(2a\) | \(0\) | \(V_1\oplus\mathfrak h/\mathbb Ca\) | \(V_1\oplus\mathfrak h\) | \(\mathbb C\) |

In particular, representatives for \(H^1_0\) and \(H^2_{2a}\) are
\[
Z_0(v,u)=B_0(v,u)-(a,u)c_0A_0,
\qquad
c_0B_{2a}(w,t),
\tag{9}
\]
with arbitrary \(v,w\in V_1\), \(u,t\in\mathfrak h\). A generator of \(H^3_{2a}\) is
\[
\Theta_{2a}=c_{-1}c_0c_1e^{2a};
\qquad [C_{2a}]=-[c_0B_{2a}(0,a)].
\tag{10}
\]
The latter relation is the image of \(Q(c_0A_{2a})\). The extra ghost classes cannot be discarded using the endpoint Euler characteristic alone.

There is no rank exception at \(n=1\): the stipulated \(a=e\) is still nonzero. The pairing of \(a^\perp\) with \(\mathfrak h/\mathbb Ca\) is perfect even then. Uniform bases are \(e-(n-1)f\) and \([f]\), whose pairing is one.

## The auxiliary current cancels at the center

For \(u\in\mathfrak h\), the field representing \(Z_0(0,u)\) is
\[
\chi_u=c\,u-(a,u)\partial c.
\tag{11}
\]
The background-charge OPE gives
\[
Qu=c\,\partial u+(\partial c)u-(a,u)\partial^2c,
\quad Qc=c\,\partial c,\quad
Q(cu)=(a,u)c\,\partial^2c,\quad
Q(\partial c)=c\,\partial^2c.
\tag{12}
\]
Thus \(\chi_u\) is closed. Furthermore, \(\Delta\chi_u=-(a,u)\mathbf1\) and \(b_{-1}\chi_u=u\). For a relative ghost-one class \(x\) of momentum \(\lambda\), the bracket and (4) therefore give
\[
\{\chi_u,x\}=-(u,\lambda)x,
\qquad
\Delta(\chi_u\cdot x)=(u,\lambda-a)x.
\tag{13}
\]
At \(\lambda=a\), the product is a relative ghost-two cocycle. The vanishing \(R^2_a=0\) in (2) makes it exact:
\[
\boxed{\quad \chi_u\cdot P=0\quad(u\in\mathfrak h).\quad}
\tag{14}
\]
For example, \(-\chi_f=\partial c-cf\) is a closed class with \(\Delta(-\chi_f)=1\), yet its product with \(P\) is zero. It cannot be used as a multiplication operator identifying the centered ghost-one and ghost-two spaces.

For an original current \(v\in V_1\), the corresponding calculation instead gives
\[
\Delta\bigl(Z_0(v,0)\cdot x\bigr)=v_0x
\qquad(x\in P).
\tag{15}
\]
The quartet identification \(P\cong V_n\) intertwines this current action: \(v_0\) commutes with the matter Virasoro operators and with the oscillator reduction. The remaining action is therefore the original weight-one action, not a new auxiliary charge.

## A perfect endpoint multiplication

Write \(\kappa_V(v,w)\mathbf1=v_1w\). The form \(\kappa_V\) is nondegenerate on \(V_1\), by the normalized invariant form and grading orthogonality. There is an exact chain-level product
\[
Z_0(v,u)\cdot\bigl(c_0B_{2a}(w,t)\bigr)
=\bigl(\kappa_V(v,w)+(u,t)\bigr)\Theta_{2a}.
\tag{16}
\]
To check it directly, the second field has the form \((\partial c)c\,W\), with \(W=w\,e^{2a}+t(-1)e^{2a}\). The ghost factor satisfies
\[
c(z)(\partial c)c(0)
=\frac{z^2}{2}(\partial^2c)(\partial c)c(0)+O(z^3).
\tag{17}
\]
The current double pole is \((\kappa_V(v,w)+(u,t))e^{2a}/z^2\). It supplies the entire constant term; the simple pole cannot contribute. The \(\partial c(z)\) correction in (11) starts at positive order against \((\partial c)c(0)\), and has no matter pole. Since \((\partial^2c)(\partial c)c/2\) is the ghost state in \(\Theta_{2a}\), the coefficient in (16) has the displayed sign.

By (9)–(10), equation (16) is perfect multiplication \(H^1_0\times H^2_{2a}\to H^3_{2a}\cong\mathbb C\). No general Frobenius-pairing convention is being assumed here.

Now take \(x,y\in P\), and write \(x\cdot y=[c_0B_{2a}(w,t)]\). Associativity and (14) imply
\[
0=\chi_u\cdot(x\cdot y)=(u,t)[\Theta_{2a}]
\qquad(u\in\mathfrak h).
\tag{18}
\]
Nondegeneracy of the hyperbolic form gives \(t=0\). This proves the product assertion in (3). Equation (5) and \(b_0c_0B=B\) prove the bracket assertion. In particular both operations vanish on \(P\times P\) whenever \(V_1=0\).

## Duality and finite scope

The affine matter pairing pairs \(\lambda\) with \(2a-\lambda\). Tensoring it with the ghost pairing normalized by \(\langle0|c_{-1}c_0c_1|0\rangle=1\) gives perfect absolute duality between ghost numbers \(p\) and \(3-p\). This is the standard algebraic BRST pairing; the affine shift is also explicit in [Lian–Zuckerman, Section 3.5](https://arxiv.org/html/hep-th/9211072#S3.SS5). Each paired fixed-momentum complex here is finite, so the pairing descends nondegenerately to cohomology.

Use the symmetric Lian–Zuckerman bilinear convention, with \(c_m^\dagger=c_{-m}\), \(b_m^\dagger=b_{-m}\), and \(Q^\dagger=Q\), as stated in [their equation (3.42)](https://arxiv.org/html/hep-th/9211072#S3.SS5). The paired ghost ground states obey \(B_{\rm abs}(c_1|0\rangle,c_0c_1|0\rangle)=B_{\rm abs}(c_0c_1|0\rangle,c_1|0\rangle)=1\); the oscillator adjoints extend this symmetric bilinear form.

On relative chains the form is \(B_{\rm rel}(x,y)=B_{\rm abs}(x,c_0y)\). Here \(c_0\) is self-adjoint, so the form is symmetric on relative ghost number one. The relative subspace \(R=\ker b_0\) is isotropic for \(B_{\rm abs}\), because \(b_0\) is self-adjoint and \(\{b_0,c_0\}=1\). The decomposition of each absolute weight-zero complex as \(R\oplus c_0R\) then makes the relative chain pairing perfect. Moreover, \(\{Q,c_0\}=-M\) preserves \(R\), so its contribution to \(B_{\rm abs}(x,\{Q,c_0\}y)\) vanishes for relative \(x,y\). This proves that the relative differential is skew-adjoint for \(B_{\rm rel}\), hence the pairing descends nondegenerately on the finite cohomology. Thus
\[
R^1_a\cong (R^1_a)^*
\quad\text{with a nondegenerate symmetric form},\qquad
H^1_a\cong(H^2_a)^*.
\tag{19}
\]
There is consequently no alternating perfect pairing on \(P\) obtained merely from its affine selfduality.

For \(n\ge2\), the entire integral momentum line \(\mathbb Za\) does give a finite cohomology algebra. At momentum \(ka\), the available level is
\[
n-(k-1)^2(n-1).
\tag{20}
\]
It is negative for every integer \(k\notin\{0,1,2\}\). Hence only the three momenta analyzed above survive, and the absolute product and bracket close on their finite direct sum. At \(n=1\), this finiteness argument does not apply, while (3) and (7)–(19) remain valid for the three specified sectors.

The full VOA multiplication, absent from the earlier Virasoro-only gate, is used essentially in (4), (12), (16), and associativity. Its centered square nevertheless collapses to current data. This yields no new modulus-two or modulus-three condition on \(\dim V_n\), and the current-free centered square is identically zero. Operations involving other momenta, other ghost degrees, or higher homotopies are not excluded by this result. No additive root grading compatible with the affine duality, integral model, or Borcherds–Kac–Moody interpretation is asserted.

## Check

The later [secondary-scalar calculation](background-charge-brst-secondary.md) tests the literal Lian–Zuckerman associator after this centered-square vanishing. For \(n\ge2\) and \(V_1=0\), its specified bilinear scalar with two auxiliary \(\chi\) insertions is well defined and identically zero. This is a separate bounded result; it does not exclude other higher operations.

The endpoint differentials and the Lian–Zuckerman conventions were checked in parallel during the derivation. The endpoint top-product coefficient was independently calculated from its actual ghost and matter OPEs. The author read the complete saved proof, including the exceptional ghost classes, the centered cancellation, relative-versus-absolute distinction, pairing parity, and \(n=1\) scope: **PASS**.

Root completed the sole independent whole-proof review of all twenty displays, both complete endpoint tables, and the primary-source operation and pairing conventions: **PASS**. The review requested only that the symmetric Lian–Zuckerman bilinear convention be named explicitly, including equation (3.42); that clarification is incorporated above. No mathematical correction remains. The note is frozen.
