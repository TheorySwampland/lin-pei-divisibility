# Eight-divisibility for an odd lattice group

Status: the averaged quadratic-current proof extends from cyclic groups to any odd finite group preserving the lattice Heisenberg algebra, under the stated actual orbifold hypotheses. It proves divisibility by eight. The argument needs no simultaneous torus conjugation and no common integral form for the group action. Two independent whole-note reviews and the source review passed.

## Theorem

Let \(L\) be positive definite, even and unimodular of rank \(24n\), with \(n\ge1\). Let an odd finite group \(G\le\operatorname{Aut}(V_L)\) preserve the lattice Heisenberg algebra. More explicitly, every \(g\in G\) acts on its currents by a lattice isometry \(\nu_g\in O(L)\), and on momentum vectors by
\[
g(e^\lambda)=\eta_g(\lambda)e^{\nu_g\lambda}.
\tag{1}
\]
Torus shifts are allowed, and the scalars \(\eta_g(\lambda)\) are not assumed to be roots of unity for arbitrary \(\lambda\).

Use the actual orbifold framework of the [finite-group elliptic theorem](finite-group-elliptic-congruence.md): \(U=V_L^G\) is strongly rational, the full anomaly is trivial with one coherent trivialization, and an actual strongly rational holomorphic conformal extension \(W\) exists with
\[
W\big|_U\cong\bigoplus_{[g]\subset G}M_{[g,1]}.
\tag{2}
\]
Here the natural untwisted Drinfeld-double labels are used, so \(M_{[g,1]}\) is the centralizer-invariant part of the \(g\)-twisted module. The label convention and actual extension are hypotheses, rather than inferences from a formal character sum. The canonical sector decomposition is [Gemünden–Keller, equation (13)](https://arxiv.org/html/1909.09626v1#S2.SS2).

Then
\[
\boxed{8\mid\dim W_n.}
\tag{3}
\]
If \(3\nmid|G|\), the finite-group elliptic congruence and the lattice divisor 24 give the stronger \(24\mid\dim W_n\). If \(3\mid n\), (3) already supplies Lin–Pei. No missing three-primary case is asserted when both \(3\mid|G|\) and \(3\nmid n\).

## Averaging and the untwisted trace

Choose \(u,v\in L\) with \(B(u,v)=1\), and put
\[
u_x=\nu_xu,\qquad v_x=\nu_xv,
\qquad
a=\frac1{|G|}\sum_{x\in G}u_x(-1)v_x(-1)\mathbf1,
\tag{4}
\]
\[
Sz=\frac1{|G|}\sum_{x\in G}
\bigl(u_xB(v_x,z)+v_xB(u_x,z)\bigr).
\tag{5}
\]
The state \(a=a_S\) is fixed by \(G\), \(S\) commutes with every \(\nu_g\), and \(S\) preserves \(L\otimes\mathbb Z_{(2)}\). Also \(\operatorname{Tr}S=2\), so the same primary argument as in [the odd cyclic theorem](lattice-odd-order-eight.md#averaged-quadratic-current) yields
\[
\operatorname{Tr}_{W_n}A=\frac{\dim W_n}{12},\qquad A=o(a).
\tag{6}
\]
Write \(R=\mathbb Z_{(2)}\) and \(\overline R\) for its integral closure in \(\mathbb C\).

On the finite ordinary grade \(E=(V_L)_n\), set \(t_g=\operatorname{Tr}_E(gA)\). Then
\[
t_g\in\overline R.
\tag{7}
\]
To see this without simultaneous conjugation, decompose \(E\) into its ordinary lattice momentum spaces. The quadratic operator \(A\) preserves each such space, while \(g\) sends the \(\lambda\)-space to the \(\nu_g\lambda\)-space. Only momenta fixed by \(\nu_g\) contribute to the trace. For these momenta, finite order gives
\(\eta_g(\lambda)^{|g|}=1\). The oscillator matrix of \(g\) is induced by the integral matrix \(\nu_g\); the oscillator and momentum matrices of \(A\) have coefficients in \(R\). Thus every nonzero trace block is an element of \(R\) times a root of unity, proving (7). No restriction is imposed on phases in the off-diagonal momentum blocks, whose traces vanish.

Independently, the complex invariant bilinear form gives
\[
A^*=A,\qquad g^*=g^{-1},\qquad t_g=t_{g^{-1}}.
\tag{8}
\]
The identity trace belongs to \(2R\): in each summand of (4), ordinary momenta pair as \(\lambda,-\lambda\), and the two oscillator composites \(u_x(-m)v_x(m)\) and \(v_x(-m)u_x(m)\) are adjoints on the same finite grade with integer traces. Averaging by odd \(|G|\) preserves that parity. This is exactly the within-grade argument in [the cyclic proof](lattice-odd-order-eight.md#untwisted-trace), with \(|G|\) summands in place of \(N\).

No nonidentity element of an odd group equals its inverse. Consequently
\[
\operatorname{Tr}_{(V_L^G)_n}A
=\frac1{|G|}\sum_{g\in G}t_g\in2\overline R.
\tag{9}
\]

## Each twisted spectrum

Fix \(g\in G\), of odd order \(r\). Since (1) is a lifted lattice action, it is a standard lift of \(\nu_g\) times a torus automorphism. A torus conjugation removes its moving shift and puts this one element in the form
\[
g'=\widehat\nu_g\exp(2\pi i h_0),\qquad
h\in(L^{\nu_g})\otimes\mathbb Q,\qquad rh\in L.
\tag{10}
\]
Indeed, \(\nu_g-1\) is invertible on its moving space, so a torus conjugation kills that component of the shift. The standard lift has odd order dividing \(r\). The remaining factors commute, and \((g')^r=1\) forces \(rh\in L\) by unimodularity. These are the same elementary torus-conjugation and lift facts used in [the cyclic normal form](lattice-odd-order-eight.md#theorem).

Every torus automorphism fixes the pure Heisenberg state \(a\). Therefore this conjugation does not change the quadratic operator or its spectrum on the corresponding twisted module. It is performed separately for each \(g\); no common conjugation of \(G\) is required.

Let \(M=|\nu_g|\), \(K=L^{\nu_g}\), and let \(P_j\) be the \(e^{2\pi ij/M}\)-eigenprojectors of \(\nu_g\). The twisted momenta are \(\lambda\in K^*-h\). Since
\[
K^*=\pi_gL\subset L\otimes R,
\qquad \pi_g=\frac1M\sum_{k=0}^{M-1}\nu_g^k,
\]
and \(rh\in L\), all these momenta belong to \(L\otimes R\).

The same quadratic zero-mode formula as in [the cyclic proof](lattice-odd-order-eight.md#twisted-eigenvalue-integrality) gives a momentum contribution
\[
\frac12B(\lambda,S\lambda)
=\frac1{|G|}\sum_{x\in G}B(u_x,\lambda)B(v_x,\lambda)\in R,
\]
and oscillator contributions equal to odd-denominator frequencies times eigenvalues of the \(R\)-integral matrix \(S\). These are integral over \(R\). Its vacuum constant is
\[
\begin{aligned}
\Delta_g(S)
&=\frac14\sum_{j=1}^{M-1}\frac{j(M-j)}{M^2}
\operatorname{Tr}(SP_j)\\
&=\frac1{2|G|M^2}\sum_{x\in G}\sum_{j=1}^{M-1}
j(M-j)B(v_x,P_ju_x)\in\overline R.
\end{aligned}
\tag{11}
\]
The second equality follows by pairing \(j\) with \(M-j\) in the sum; it does not require individual \(\nu_x\) to commute with \(P_j\). Every coefficient \(j(M-j)/(2|G|M^2)\) belongs to \(R\), since both orders are odd. The projectors have only the odd denominator \(M\), and their remaining entries are cyclotomic integers.

Thus every eigenvalue of \(A\) on a finite grade of the full \(g\)-twisted module is integral over \(R\). Since \(a\in V_L^G\), the selected centralizer-invariant subspace is preserved by \(A\), and its trace is also in \(\overline R\). This restriction of the spectrum does not require an integral lattice for the centralizer action.

## Inverse conjugacy class

Under the coherent untwisted Drinfeld-double labels, duality is
\[
(M_{[g,1]})^*\cong M_{[g^{-1},1]}.
\tag{12}
\]
In the equivalent description by \(G\)-equivariant vector bundles on \(G\), duality takes the fibre at \(g\) to the dual fibre at \(g^{-1}\); the dual of the trivial centralizer representation is trivial. This is the duality for the natural equivalence fixed in the hypotheses, not an independent choice of centralizer phases.

The classes \([g]\) and \([g^{-1}]\) are distinct for every nonidentity \(g\) in an odd group. If \(xgx^{-1}=g^{-1}\), conjugating repeatedly by the odd-order element \(x\) would give \(g=g^{-1}\), forcing \(g=1\).

The even quasiprimary state \(a\) has transposed zero-mode actions on the two contragredient modules in (12), so their weight-\(n\) traces agree. Every nonidentity pair therefore contributes twice an element of \(\overline R\). Equation (9) handles the identity sector. Hence (6) gives
\[
\frac{\dim W_n}{24}\in\overline R\cap\mathbb Q=\mathbb Z_{(2)},
\]
which proves (3).

## Scope

The common Heisenberg algebra is essential to the construction of the integral matrix \(S\). No simultaneous lattice normal form is asserted for an arbitrary finite subgroup of the automorphism group of a rooted lattice VOA. When \(L\) has no roots, its weight-one space is exactly its lattice Heisenberg space, so every automorphism preserves that space and the generated Heisenberg algebra; the theorem applies whenever the stated full orbifold hypotheses hold.

The conclusion concerns the actual extension and coherent sector selection in (2). It neither constructs a nonabelian orbifold from a character sum nor supplies the three-part in the remaining order-divisible-by-three cases.
