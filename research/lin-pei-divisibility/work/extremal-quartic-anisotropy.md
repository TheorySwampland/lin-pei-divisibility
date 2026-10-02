# A forced nonradial quartic self-OPE invariant

Status: conditional on an actual extremal charge-48 VOA in the fixed class. Its weight-four self-OPE norm \(B(S(a,a),S(a,a))\), for \(a\in P_3\), cannot be a constant multiple of \(B(a,a)^2\). This follows from the reviewed symmetric and exterior projection identities by an exact trace calculation, without positivity. It is not a nonexistence theorem or a conclusion about the full quartic zero-mode trace. Independent whole-note review passed.

Retain the notation of [the symmetric primary product](extremal-symmetric-product.md) and [the commutator spectrum](extremal-commutator-spectrum.md):

\[
\begin{gathered}
P=P_3,\quad D=42987519,\quad
D_4=40448921875,\quad D_5=8463511703277,\\
K=-\frac{104725}{4},\quad g=\frac{75}{2096},\quad
\operatorname{Tr}_P\psi_a\psi_b=KB(a,b),\\
H=S^*S,\quad H^2=1593H,\quad \operatorname{rank}H=D_4.
\end{gathered}
\tag{1}
\]

Here \(S(a,b)=\Pi_{P_4}(a_1b)\), and \(\operatorname{Sym}^2P\) is identified with symmetric endomorphisms by \(a\odot b\mapsto(aB(b,\cdot)+bB(a,\cdot))/2\), with bilinear form \(\operatorname{Tr}(XY)\). No Hermitian adjoint or integral form is used.

## The tensor operator and its trace

Choose a complex orthonormal basis \(u_i\) of \(P\), set \(\psi_i=\psi_{u_i}\), and define

\[
\mathcal T=\sum_i\psi_i\otimes\psi_i\quad\text{on }P\otimes P.
\tag{2}
\]

The operator is basis independent and preserves the symmetric and exterior squares. Write \(T\) for its symmetric restriction. Its matrix elements in the symmetric-square convention are

\[
B_{\rm sym}(T(a\odot b),c\odot d)
=\frac12\bigl(B(\psi(a,c),\psi(b,d))+B(\psi(a,d),\psi(b,c))\bigr).
\tag{3}
\]

Its exterior restriction is the negative of the commutator operator from the reviewed spectrum note. This sign follows directly from contracting the alternating trilinear form. Its squared trace is therefore

\[
\begin{aligned}
\operatorname{Tr}_{\Lambda^2P}\mathcal T^2
&=D\left(\frac{8375}{8}\right)^2
+D_5\left(\frac{325}{8}\right)^2
+\left(\frac{D(D-1)}2-D-D_5\right)\left(\frac38\right)^2\\
&=\frac{905213093476820625}{64}.
\end{aligned}
\tag{4}
\]

On the full tensor square, the quadratic trace form gives

\[
\operatorname{Tr}_{P\otimes P}\mathcal T^2
=\sum_{i,j}\bigl(\operatorname{Tr}_P\psi_i\psi_j\bigr)^2
=K^2D.
\]

Consequently

\[
\boxed{\operatorname{Tr}_{\operatorname{Sym}^2P}T^2
=\frac{980619381258676875}{64}.}
\tag{5}
\]

## The fully symmetric tensor

Let \(\Phi\) be the fully symmetric four-tensor defined in the symmetric-product note, and let \(\Phi_{\rm op}\) denote its operator on \(\operatorname{Sym}^2P\). Thus

\[
B_{\rm sym}(\Phi_{\rm op}(a\odot b),c\odot d)=\Phi(a,b,c,d).
\]

Let \(I\) denote the identity endomorphism of \(P\), regarded as a vector in \(\operatorname{Sym}^2P\), and put

\[
R(X)=\operatorname{Tr}(X)I.
\]

The reviewed Gram and trace identities become

\[
H=T+\Phi_{\rm op}-gR,\qquad
\Phi_{\rm op}(I)=(K+gD)I,
\qquad T(I)=-KI.
\tag{6}
\]

There is also a useful exact orthogonality:

\[
\operatorname{Tr}(T\Phi_{\rm op})=0.
\tag{7}
\]

To see it, write \(f_{iac}=B(\psi(u_i,u_a),u_c)\). A summand in the contraction in (7) is \(f_{iac}f_{ibd}\Phi_{abcd}\). It vanishes on summing \(a,c\), because the first factor is antisymmetric in those indices and \(\Phi\) is fully symmetric. The second term in (3) has the same property. This is bilinear tensor orthogonality, not a positivity argument.

Since \(R^2=DR\), equations (6) give

\[
\operatorname{Tr}R^2=D^2,\qquad
\operatorname{Tr}(TR)=-KD,\qquad
\operatorname{Tr}(\Phi_{\rm op}R)=(K+gD)D.
\]

Expand the square of (6), use (7), and use \(\operatorname{Tr}H^2=1593^2D_4\). It follows that

\[
\boxed{\displaystyle
\operatorname{Tr}\Phi_{\rm op}^2
=1593^2D_4-\operatorname{Tr}T^2+g^2D^2
=\frac{22355290718576173125}{256}.}
\tag{8}
\]

## The nonzero harmonic part

Define the radial metric tensor

\[
\mathcal M(a,b,c,d)
=B(a,b)B(c,d)+B(a,c)B(b,d)+B(a,d)B(b,c).
\]

Its operator is \(2\operatorname{Id}_{\operatorname{Sym}^2P}+R\), and its contraction in two indices is \((D+2)B\). Put

\[
\lambda=\frac{K+gD}{D+2}
=\frac{24192275}{687800336},\qquad
\Phi_h=\Phi-\lambda\mathcal M.
\tag{9}
\]

Then \(\Phi_h\) is fully symmetric and has zero contraction in any pair of indices. Equivalently, \(\Phi_h(a,a,a,a)\) is a harmonic quartic polynomial for the complex bilinear form \(B\). This is a tensor decomposition relative to \(B\); it asserts no orthogonal-group action by VOA automorphisms.

The trace-free property implies

\[
\Phi_{h,\rm op}(I)=0,\qquad
\operatorname{Tr}\Phi_{h,\rm op}=0,
\qquad
\operatorname{Tr}\bigl(\Phi_{h,\rm op}(2\operatorname{Id}+R)\bigr)=0.
\]

Also \(\operatorname{Tr}(2\operatorname{Id}+R)^2=3D(D+2)\). Equations (8)–(9) therefore give the nonzero exact value

\[
\boxed{\displaystyle
\operatorname{Tr}\Phi_{h,\rm op}^2
=\frac{7507211342219776311328125}{85975042}\ne0.}
\tag{10}
\]

In particular, \(\Phi_h\ne0\). The inference uses only that a zero tensor has zero squared trace; no inference from positive definiteness is being made.

**Theorem.** There is no scalar \(c_0\in\mathbb C\) such that

\[
B(S(a,a),S(a,a))=c_0B(a,a)^2
\quad\text{for every }a\in P.
\tag{11}
\]

**Proof.** The symmetric-product Gram identity gives

\[
B(S(a,a),S(a,a))=\Phi(a,a,a,a)-gB(a,a)^2.
\]

If (11) held, polarization of a homogeneous quartic would imply \(\Phi=(c_0+g)\mathcal M/3\). Its contracted trace would then force that scalar to equal \(\lambda\), giving \(\Phi_h=0\), contrary to (10). ∎

There are consequently two norm-one primaries with different self-OPE norms. Indeed, if the self-OPE quartic were constant on \(B(a,a)=1\), complex scaling would make it a constant multiple of \(B(a,a)^2\) on the dense set of nonisotropic vectors, and hence everywhere as a polynomial.

## The scope of the conclusion

This proves that the weight-four self-OPE contribution cannot be discarded as a universally radial invariant in the [quartic recursion](extremal-quartic-trace.md). It does not evaluate every vacuum projection in that recursion. In particular, the separate primary-twelve Casimir pairing can still enter, and the present argument does not exclude cancellations that make the full \(\operatorname{Tr}_{V_3}o(a)^4\) radial. No conclusion about integral characteristic polynomials, an integral VOA form, or Lin–Pei divisibility follows from (10).

## Verification

Run `uv run research/lin-pei-divisibility/work/extremal_quartic_anisotropy_check.py`. The check verifies the tensor contractions on independent finite test tensors, the trace decomposition, and every rational value in (4)–(10). It does not construct the hypothetical VOA or its OPE tensors.

## Review

The numerical values and tensor contractions were independently checked by the authors of the symmetric and exterior calculations. A separate reviewer then audited the complete note: the normalized symmetric-square trace, tensor orthogonality, full/exterior trace splitting, cancellation of the mixed terms, radial harmonic projection, exact nonzero rational value, and polarization argument. The reviewer independently reproduced the arithmetic and ran the script. The audit passed without correction and confirmed that no conclusion about the full quartic trace, VOA existence, or arithmetic is asserted.
