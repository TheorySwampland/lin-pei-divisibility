# Global descent of the critical sphere source

The critical sphere homotopy has an actual integral elliptic return, but its boundary acquires a vacuum contact in the first relevant smoothing jet. The ordinary return is a chain map. The selected weight-two bridge is a different operation and retains the marked quadratic defect after the stress and rotation corrections are included.

This branch also constructs integral global Tate kernels for the collective divisor \(x^4=1\), with an integral collective residue and actual finite-energy current actions. Their split-branch expressions contain quarters. Passing from this collective divisor to the constant \(C_4\) permutation source requires a chiral collision map that has not been constructed. Its missing highest coherence is identified by the explicit fourfold sphere ladder.

These are new author derivations awaiting independent review. [ENTRY.md](../ENTRY.md) was reread in full for this batch. The arithmetic representative, conformal seed and integral coordinate action from the current unit are adopted with their stated scope. This note proves neither the selected integrality nor a counterexample.

## The actual elliptic source and its connection

Let \(R\) be the chosen DVR, \(S\) its integral conformal seed, \(D=\operatorname{rank}S_n\), and \(c=24n\). Use the original mixed coevaluation and sphere primitive

\[
c_n=\sum_i\varphi_i\otimes u_i,\qquad
c_0=\varphi_0\otimes\mathbf1,\qquad
h_n=\sum_i z^{-1}u_i\otimes\varphi_i\otimes\mathbf1,
\]

where \(u_i\in S_n\) and \(\varphi_i\in S_n^\vee\) are literal dual bases. The identification \(S^\vee\simeq S^\#\) always uses the original invariant form.

For a mode \(A=a_m\) of conformal degree \(d=\operatorname{wt}(a)-m-1\), define the seam boundary and physical return by

\[
\begin{aligned}
d_q(A\otimes\varphi\otimes v)
&=\varphi\otimes Av-q^d(\varphi\circ A)\otimes v,\\
\rho_q(\varphi\otimes v)
&=\varphi(q^{L_0-n}v).
\end{aligned}
\tag{1}
\]

The relation \(q^{L_0}Aq^{-L_0}=q^dA\) proves \(\rho_qd_q=0\). The specific creator source has no negative powers of the smoothing parameter in its differential, and

\[
\boxed{d_qh_n=c_n-Dq^nc_0,\qquad
\rho_q(c_n)=\rho_q(Dq^nc_0)=D.}
\tag{2}
\]

The companion [elliptic contact note](elliptic-sphere-contact.md) supplies the full derivation, the two-parameter quadratic source, and the stress/symmetry correction. It distinguishes this finite seam calculation from a theorem identifying the complete integral seam complex with global elliptic chiral homology.

There is an exact logarithmic connection on the displayed source. If \(v\) has grade \(s\), let \(E_0\) act on \(\varphi\otimes v\) by \(s\), and let \(E_1\) act on \(A\otimes\varphi\otimes v\) by \(s+d\). Put \(\partial=q\,d/dq\). Then

\[
(\partial+E_0)d_q=d_q(\partial+E_1).
\tag{3}
\]

Indeed, the first boundary term has output grade \(s+d\). In the second term, differentiating \(q^d\) supplies the missing \(d\) in addition to the output grade \(s\). Thus (3) retains the derivative of the seam coefficient.

For the physical return, the connection is

\[
\nabla_j^{\mathrm{cyl}}=\partial+E_j-n,
\qquad
\partial\rho_q=\rho_q\nabla_0^{\mathrm{cyl}}
\tag{4}
\]

as an identity on variable chains. On the selected source,

\[
\nabla_1^{\mathrm{cyl}}h_n=0.
\tag{5}
\]

Both terms in (2) are horizontal as well: the critical state has energy \(n-n=0\), while the derivative of \(q^n\) cancels the vacuum energy \(-n\). The ordinary grading \(n\) is therefore not a nonzero total eigenvalue that can contract this physical elliptic chain.

The nodal fiber alone also loses the relevant information:

\[
c_n=d_qh_n\pmod{q^n},\qquad
q^n\rho_q(c_n)=Dq^n.
\tag{6}
\]

The first return contact occurs in the \(n\)-th smoothing jet, which the factor \(q^{-n}\) selects. The node is \(q=0\); algebraically setting the twist to \(q=1\) recovers the sphere formula but is not a nodal specialization.

## Stress correction and the remaining bridge

Let \(\beta_q=\partial d_q\), holding the chain generators fixed. Differentiating the return identity gives

\[
F_{\omega,q}d_q=-\rho_q\beta_q,\qquad
\beta_qh_n=-nDq^nc_0.
\tag{7}
\]

Here \(F_{\omega,q}\) inserts the actual \(L_0\) before return. With \(\tau=(D/12)\omega\), equation (7) gives

\[
F_{\tau,q}d_qh_n=\frac{nD^2}{12}.
\tag{8}
\]

Subtracting \((nD/12)\rho_q\) replaces \(L_0\) by \(L_0-n\). It changes the two endpoint values from \((\mathcal T_2,0)\) to \((0,-\mathcal T_2)\), so (8) is unchanged. This is an explicit movement of the contact to the vacuum endpoint.

The actual weight-two map is

\[
\Theta_q(\varphi\otimes v)(a)
=\varphi(o(a)q^{L_0-n}v),\qquad a\in M=S_2.
\]

It takes values in the inherited \(M^\#\). On the two critical endpoints,

\[
\Theta_q(c_n)=\tau,\qquad
\Theta_q(Dq^nc_0)=0.
\tag{9}
\]

For \(c=c_n\), \(v=Dc_0\), \(h=h_n\) and \(x=q^n\), the integral quadratic chains are

\[
K_q=h\otimes c+xv\otimes h,\qquad J=h\otimes h.
\]

They satisfy

\[
d_qK_q=c\otimes c-x^2v\otimes v,\qquad
(\sigma-1)K_q=d_qJ,\qquad
(\sigma+1)J=0.
\tag{10}
\]

The bridge evaluator, with independent return parameters when needed, is

\[
\Psi(z_1\otimes z_2)
=\frac n2B(\Theta_{q_1}z_1,\Theta_{q_2}z_2).
\tag{11}
\]

It is a literal finite sum of two mode returns against an original \(B\)-dual basis of \(M\), and

\[
\boxed{\Psi(dK)=\frac n2B(\tau,\tau)
=\frac{n^2D^2}{24}.}
\tag{12}
\]

Thus the known integral chain map \(\rho_q\) does not by itself extend the marked bridge (11). Every correction displayed in (2), (7), and the differentiated version of (10) lies in the subcomplex with a vacuum endpoint. The bridge kills that subcomplex by (9). Such corrections cannot change its secondary obstruction.

## The holomorphic normalization on original seed insertions

There is a genuine place for module-channel exhaustion in the elliptic construction. Write

\[
P(q)=\sum_{r\ge0}(\operatorname{rank}S_r)q^r\in1+qR[[q]].
\]

For an original state \(a\in S\), define

\[
\pi_q(a)=\frac{\operatorname{Tr}_S(o(a)q^{L_0})}{P(q)}
\in R[[q]].
\tag{13}
\]

The numerator is integral coefficientwise and \(P\) is an integral unit. Thus \(\pi_q(\mathbf1)=1\).

The [integral Tate-current construction](integral-chiral-evaluation.md#holomorphicity-determines-the-torsionfree-vacuum-quotient) proves that the actual residue relations are annihilated by this return, with its node frames and finite-jet comparison retained. On a finite jet \(A_N=R[q]/(q^{N+1})\), let \(H_N\) denote that actual residue-coinvariant module. Its characteristic-zero identification and holomorphicity give

\[
(H_N)_K\simeq K[q]/(q^{N+1}),
\]

and the return is nonzero there. Therefore the induced map

\[
\pi_N:H_N\longrightarrow A_N
\tag{14}
\]

splits by the vacuum section, and its kernel is exactly the \(R\)-torsion submodule. Indeed, its kernel vanishes after scalar extension to \(K\); conversely all torsion maps to zero in the \(R\)-free target. This argument needs no finite generation or uniform torsion exponent.

This constructs the normalized torsion-free vacuum quotient from actual state traces, rather than selecting a rank-one lattice freely. The use of holomorphicity is the generic one-dimensional coinvariant space, not a finite vacuum-grade operator identity. The finite-recursion boundary reported by the critical-order branch consequently does not replace this input.

Formula (13) has the source \(S\). It does not imply integrality for arbitrary \(\Theta_q(z)\in S^\#\), nor for the pairing of two such states in (11). Identifying those sources would discard the same inherited duality defect as before.

## An integral collective kernel on the four-torsion divisor

The global scalar kernel can be made integral without first separating its four poles. Let \(x\) be the multiplicative coordinate on the Tate annulus, and define

\[
\Theta(x,q)=(1-x)\prod_{m\ge1}
\frac{(1-q^mx)(1-q^mx^{-1})}{(1-q^m)^2},
\qquad
\mathcal K(x,q)=x\partial_x\log\Theta(x,q).
\tag{15}
\]

Direct differentiation gives the annular expansion

\[
\mathcal K(x,q)
=-\sum_{m\ge1}\frac{x^m}{1-q^m}
+\sum_{m\ge1}\frac{q^mx^{-m}}{1-q^m}.
\tag{16}
\]

The product identity \(\Theta(qx,q)=-x^{-1}\Theta(x,q)\) gives

\[
\mathcal K(qx,q)=\mathcal K(x,q)-1.
\tag{17}
\]

This is the period obstruction to descending the one-pole sphere primitive as a scalar elliptic function.

For \(r=1,2,3\), define directly over \(R\)

\[
\boxed{
k_r(x,q)=
-\sum_{\substack{m>0\\m\equiv r\ (4)}}\frac{x^m}{1-q^m}
+\sum_{\substack{m>0\\-m\equiv r\ (4)}}\frac{q^mx^{-m}}{1-q^m}.
}
\tag{18}
\]

The constant coefficient is

\[
k_r(x,0)=-\frac{x^r}{1-x^4}.
\tag{19}
\]

Every positive \(q\)-coefficient in (18) is a finite Laurent polynomial. Consequently

\[
k_r\in R[x,x^{-1},(x^4-1)^{-1}][[q]].
\tag{20}
\]

Over a characteristic-zero extension containing \(i\), the same kernel is

\[
k_r(x,q)=\frac14\sum_{a=0}^3 i^{-ra}\mathcal K(i^ax,q).
\tag{21}
\]

Equation (17) and the vanishing of the nontrivial character sum show that \(k_r\) is elliptic: \(k_r(qx,q)=k_r(x,q)\). It has \(\mu_4\)-weight \(r\) under \(x\mapsto tx\), \(t^4=1\). The coefficient \(1/4\) in (21) has already canceled in the integral expression (18); no averaging is used to define (18).

The neutral average retains the period contact:

\[
\frac14\sum_{a=0}^3\mathcal K(i^ax,q)
=\mathcal K(x^4,q^4),
\]

whose shift under \(x\mapsto qx\) is \(-1\). Thus removing the charged period defect does not remove the neutral vacuum return.

## Collective residue and finite current support

Let \(f=x^4-1\), \(\Lambda=R[x]/(f)\), and \(D_4=\operatorname{Spec}\Lambda\). This is a finite flat divisor, including at two. For a polynomial \(g\) reduced modulo \(f\) to degree at most three, its collective residue is

\[
\operatorname{Res}_{D_4}\frac{g(x)\,dx}{x^4-1}=[x^3]g.
\tag{22}
\]

This follows from the coefficient of \(x^{-1}\) in the expansion at infinity. It is integral over \(R\). More generally, reduce a numerator modulo \(f^m\) to degree less than \(4m\); the collective residue of \(g\,dx/f^m\) is its \(x^{4m-1}\) coefficient. Laurent numerators are allowed, because \(x\) is invertible modulo \(f^m\) and its inverse has an integral polynomial representative.

The pairing \((u,v)\mapsto[x^3](uv\bmod f)\) is perfect over \(R\); its matrix on \(1,x,x^2,x^3\) is the invertible anti-diagonal matrix. This is a perfect scalar residue pairing on \(\Lambda\), not a perfect VOA pairing.

After separating the four generic branches, the residue of \(k_r\,dx/x\) at \(x=\alpha\), \(\alpha^4=1\), is \(\alpha^r/4\). Hence for \(p(x)\in\Lambda\),

\[
\operatorname{Res}_{D_4}\bigl(k_r p\,dx/x\bigr)
=[x^{4-r}]p\qquad(r=1,2,3).
\tag{23}
\]

Equations (22)–(23) keep collective integrality distinct from the generally nonintegral individual branch residues.

For a fixed jet \(N\), put

\[
B_N=A_N[x,x^{-1},f^{-1}].
\tag{24}
\]

This ring is stable under every \(x\)-Hasse derivative. Expand \(f(x+t)^{-1}\) as a formal series in \(t\); its constant term \(f(x)\) is invertible in \(B_N\), and the remaining coefficients are obtained using integral geometric-series operations. Thus (18) supplies finite-jet, finite-state-support currents over this ring. For a homogeneous state \(a\) of weight \(h\), the relevant original-field expression is

\[
a\otimes x^{h-1}k_r(x,q)\,dx,
\tag{25}
\]

corresponding to the modified field \(x^{-1}Y(x^{L_0}a,x)\,dx\).

The [integral Hasse-current construction](integral-hasse-residue.md) supplies the full divided-translation quotient and the bracket
\[
[a\otimes F,b\otimes G]
=\sum_{j\ge0}(a_jb)\otimes G\,\partial_x^{[j]}F.
\tag{26}
\]
For Laurent-polynomial coefficients, that quotient is already alternating at two. For the localization (24), the same Hasse relations and bracket are defined, but its identification with an alternating abstract current quotient requires the additional localization argument; it is not silently imported from the polynomial theorem.

There is nevertheless an actual Lie action for the residue operations used here. Expanding a member of \(B_N\) at \(x=0\) gives a Laurent series bounded below. On each fixed-energy input, its mode residue is a finite sum by truncation. These operators lie in \(\operatorname{End}_R(S\otimes_R A_N)\), and their commutators obey (26). All squares act by zero. This establishes the integral residue representation without identifying its higher homology with that of an unspecified completion or quotient. Fixed pole order and finite state support are retained throughout.

The scalar collective residue annihilates all positive Hasse derivatives. It therefore supplies exact Hasse adjoints in this source. It does not construct the chiral module obtained when the four generic insertions collide in the special fiber.

## The fourth coherence requires the collision map

The full constant-\(C_4\) sphere ladder is constructed in [dyadic-sphere-transgression.md](dyadic-sphere-transgression.md). Its top chain is \(h_n^{\otimes4}\), on which cyclic rotation has the Koszul sign \(-1\). The required highest evaluator relation is the vanishing of the selected value on its boundary; on the residual odd-\(n\), even-\(D\) branch, that value is

\[
a_n=\frac D4\bmod R.
\tag{27}
\]

The collective kernel and residue above do not yet provide that fourth cochain.

The arithmetic contact has a concrete finite flat model. Regard
\(\Lambda=R[x]/(x^4-1)\) as the group algebra of the constant cyclic group, and let \(R_\pm\) be the modules where \(x\) acts by \(\pm1\). There is an exact sequence

\[
0\longrightarrow R_-
\xrightarrow{\,1\mapsto x-1\,}
R[x]/(x^2-1)
\xrightarrow{\,x\mapsto1\,}
R_+\longrightarrow0.
\tag{28}
\]

A group-equivariant section would require an invariant lift \(a+bx\) of one. Invariance gives \(a=b\), while augmentation gives \(2a=1\). Thus (28) is nonsplit at two. Tensoring it with the actual seed \(S\) gives a genuine torsion-free vacuum-type \(S\)-module extension. It splits as an \(S\)-module by vacuum projectivity, but not equivariantly for the constant \(C_4\) action. This is an actual collision of the \(+1\) and \(-1\) branches, not an inference from the rank of conformal blocks.

In the periodic resolution, \(x-1=-2\) and the norm is zero on \(R_-\), so the corresponding odd cohomology is \(R/2R\). The top sign contact in the sphere ladder can therefore retain a secondary two-torsion value even though (22) is a perfect integral residue pairing.

Finally, \(\mu_4\)-comodules are graded and their invariant projection is exact. The cyclic permutation source instead carries a module structure over \(R[C_4]=\mathcal O(\mu_4)\). These are different categories at two. Moreover the actual closed chain \(h_n\) has total conformal weight zero. Assigning weight \(n\) to only its state leg is not a coordinate action on the whole sphere primitive; its Ward correction must be included. Exact \(\mu_4\) invariants cannot simply be substituted for the constant-\(C_4\) coherence calculation.

The remaining concrete map is an integral chiral collision construction on the finite flat divisor \(D_4\), compatible with the original mixed coevaluation, the stress return (7), and the top sign relation of the fourfold ladder. The current kernels (18), residue (22), and genuine holomorphic normalization (14) specify three parts of that comparison. They do not supply the marked two-dual-state bridge or its fourth coherent extension. No marked vanishing is proved.
