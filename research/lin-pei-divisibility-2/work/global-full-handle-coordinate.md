# Full handle coordinate transfer and the selected trace

Author derivation, 2026-10-27, batch 44 from `6566892`. The [entry](../ENTRY.md) and current next step were read in full. The complete ordinary weight-two coevaluation has an explicit transport to the cylinder coordinate, including its current descendants. The difference is an actual state tensor. After two zero-mode residues, it compares the two full handle returns and the current return to the selected first trace.

The resulting global relation is

\[
\boxed{
\mathcal O_V(\rho)-\frac12\mathcal J_V(\rho)
=\frac n{12}P_V(0),\qquad \rho=e^{2\pi i/3}.
}
\tag{1}
\]

Here \(\mathcal O_V\) is the full ordinary weight-two handle trace and \(\mathcal J_V\) is the current inverse-Gram trace, defined below. This is a rational value of an actual complete OPE source, and its class modulo \(\mathbb Z\) is the Lin–Pei obstruction. Its integrality has not been proved. The calculation also identifies the full primary-pair trace left at the critical coefficient of the cylinder handle. Moving the stress term into the coordinate correction does not cancel its arithmetic class.

## The complete ordinary source

Let \(V\) satisfy the [specified hypotheses](../input/01-lin-pei-divisibility.md), with \(c=24n\), ordinary energy \(H=L_0\), translation \(T=L_{-1}\), and normalized invariant bilinear form \(B\). Put

\[
N_1=\dim V_1,\qquad N_2=\dim V_2,\qquad
d=\dim V_n,\qquad \kappa=c/2=12n.
\tag{2}
\]

The [nonseparating handle construction](global-stress-handle-regluing.md#the-actual-handle-source) uses an actual sphere four-point block, sews the two insertion marks, and then takes the two zero-mode residues. For an inhomogeneous state, extend \(o\) linearly over its ordinary homogeneous components. Equivalently, use the geometric field

\[
X(v,z)=Y(z^H v,z),\qquad
o(v)=\operatorname{CT}_zX(v,z).
\tag{3}
\]

For a homogeneous state of weight \(k\), this is the residue \(\operatorname{Res}_z z^{k-1}Y(v,z)\) used in the preceding note. Formula (3) also keeps the vacuum and current components introduced by a coordinate change. Taking a fixed weight-two residue of the unmodified field of an inhomogeneous state would incorrectly omit those components.

Let \(\mathfrak c_1\) and \(\mathfrak c_2\) be the full inverse-Gram tensors of \(V_1\) and \(V_2\) for \(B\). Let

\[
P_2=\{a\in V_2:L_m a=0\text{ for every }m>0\}
\tag{4}
\]

be the ordinary primary subspace, and write \(\mathfrak c_P\) for its inverse-Gram tensor. Self-contragredience gives \(L_1V_1=0\). Since \(L_1Ta=2a\) on \(V_1\) and \(B(\omega,\omega)=\kappa\ne0\), there is a nondegenerate orthogonal decomposition

\[
V_2=\mathbb C\omega\perp P_2\perp TV_1.
\tag{5}
\]

All descendants in \(TV_1\) are retained. The three tensors obey

\[
\boxed{
\mathfrak c_2
=\frac{\omega\otimes\omega}{\kappa}
+\mathfrak c_P+\frac12(T\otimes T)\mathfrak c_1.
}
\tag{6}
\]

The factor \(1/2\) comes from \(B(Ta,Tb)=2B(a,b)\), not from a choice to discard a current channel. The restriction of the normalized state form to currents has the sign convention

\[
a_1b=-B(a,b)\mathbf1\qquad(a,b\in V_1).
\tag{7}
\]

For a tensor \(C=\sum_i u_i\otimes v_i\), define its return on \(V_h\) by

\[
\mathsf R_h(C)=\sum_i o(u_i)o(v_i)|_{V_h}.
\tag{8}
\]

Thus the full ordinary handle, current return, and primary return are

\[
C_{h,2}=\mathsf R_h(\mathfrak c_2),\qquad
C_{h,1}=\mathsf R_h(\mathfrak c_1),\qquad
Q_h=\mathsf R_h(\mathfrak c_P).
\tag{9}
\]

Because \(o(Ta)=-a_0\), (6) gives the exact operator identity

\[
\boxed{C_{h,2}=\frac{h^2}{12n}I+Q_h+\frac12C_{h,1}.}
\tag{10}
\]

In the notation of the preceding note, the complete nonstress return is therefore \(R_h=Q_h+C_{h,1}/2\). Neither summand is assumed integral.

## Transport both the state and the pairing

Use the cylinder VOA

\[
Y[v,z]=Y(e^{zH}v,e^z-1),\qquad
\widetilde\omega=\omega-n\mathbf1,\qquad
T[\ ]=L[-1]=T+H.
\tag{11}
\]

These coordinate conventions are described in [Mason–Tuite, §2.7, equations (14)–(19)](https://library.slmath.org/books/Book57/files/40mason.pdf). Write \(B[\ ]\) for the normalized invariant form of this VOA. Its bracket grading and pairing are used at the transported handle; the original \(B\) is not reused as a new metric on the same inhomogeneous states.

The grade-two transport is the triangular map

\[
\Phi_2(a)=a+\frac12L_1a-\frac1{12}L_2a
\quad(a\in V_2).
\tag{12}
\]

On the decomposition (5), it reads

\[
\Phi_2(\omega)=\widetilde\omega,\qquad
\Phi_2(p)=p\ (p\in P_2),\qquad
\Phi_2(Ta)=Ta+a=T[\ ]a\ (a\in V_1).
\tag{13}
\]

These images span \(V[2]\), with the same dimensions as in (5). The bracket Virasoro relations and the highest OPE coefficients give

\[
\begin{aligned}
B[\ ](\widetilde\omega,\widetilde\omega)&=\kappa,\\
B[\ ](p,p')&=B(p,p'),\\
B[\ ](T[\ ]a,T[\ ]b)&=2B(a,b),
\end{aligned}
\tag{14}
\]

and the three summands are mutually orthogonal. Thus \(\Phi_2\) is an isometry between these two graded paired spaces. This verifies the needed transport directly in grade two; it requires no integral preservation of (12).

In particular, the complete transported coevaluation is

\[
\boxed{
\mathfrak c_2[\ ]
=(\Phi_2\otimes\Phi_2)\mathfrak c_2
=\frac{\widetilde\omega\otimes\widetilde\omega}{\kappa}
+\mathfrak c_P
+\frac12((T+1)\otimes(T+1))\mathfrak c_1.
}
\tag{15}
\]

The symbol \(1\) in \(T+1\) is the inclusion of \(V_1\) into the state space. It is distinct from the vacuum label \(\mathbf1\).

Using the old form on the images would give a different operation: for example,

\[
B(\widetilde\omega,\widetilde\omega)=\kappa+n^2,
\qquad B(Ta+a,Tb+b)=3B(a,b).
\tag{16}
\]

Those are not the norms in (14). Formula (15) retains the transported coevaluation at both ends of the seam, rather than selecting a new inverse Gram tensor using (16).

Subtracting (15) from (6) gives the full state-tensor comparison

\[
\boxed{
\begin{aligned}
\mathfrak c_2-\mathfrak c_2[\ ]
={}&\frac{\omega\otimes\mathbf1+\mathbf1\otimes\omega}{12}
-\frac n{12}\mathbf1\otimes\mathbf1\\
&-\frac12(T\otimes1+1\otimes T+1\otimes1)\mathfrak c_1.
\end{aligned}
}
\tag{17}
\]

The full primary coevaluation cancels as a state tensor. The current terms have not been removed by a trace argument.

## The first trace comparison

Apply the same componentwise zero-mode operation (8) to (15). Since

\[
o(\widetilde\omega)=H-n,
\qquad o(T[\ ]a)=o(Ta+a)=0,
\tag{18}
\]

the transported return is

\[
\boxed{
C_{h,2}[\ ]=\mathsf R_h(\mathfrak c_2[\ ])
=\frac{(h-n)^2}{12n}I+Q_h.
}
\tag{19}
\]

Equivalently, the complete source difference (17) evaluates to

\[
\boxed{
C_{h,2}-C_{h,2}[\ ]-\frac12C_{h,1}
=\left(\frac h6-\frac n{12}\right)I.
}
\tag{20}
\]

At the critical grade,

\[
C_{n,2}[\ ]=Q_n,
\qquad
\boxed{
\operatorname{Tr}\left(C_{n,2}-C_{n,2}[\ ]-\frac12C_{n,1}\right)
=\frac{nd}{12}.
}
\tag{21}
\]

The cylinder return still contains every primary-pair zero-mode product. Its critical value is not zero merely because the shifted stress action is zero there.

There is a source description of the current cancellation in (20). After subtracting \(\mathfrak c_1/2\) from (17), its current part is

\[
-\frac12\bigl(T[\ ]\otimes1+1\otimes T[\ ]\bigr)\mathfrak c_1.
\tag{21a}
\]

Each summand has an actual cylinder-translation label on one leg, whose zero mode vanishes by (18). Thus the passage from (17) to (20) uses a specified source in the kernel of the two-zero-mode map. It does not discard the original current coevaluation. Its inverse-Gram coefficient and the factor \(1/2\) are still part of the source if an integral comparison is sought.

Let \(f(\tau)=P(j(\tau))=\operatorname{Tr}_Vq^{H-n}\), let \(D=q\,d/dq\), and define

\[
\begin{aligned}
\mathcal O(\tau)&=\sum_hq^{h-n}\operatorname{Tr}C_{h,2},\\
\mathcal B(\tau)&=\sum_hq^{h-n}\operatorname{Tr}C_{h,2}[\ ],\\
\mathcal J(\tau)&=\sum_hq^{h-n}\operatorname{Tr}C_{h,1},\\
\mathcal P(\tau)&=\sum_hq^{h-n}\operatorname{Tr}Q_h.
\end{aligned}
\tag{22}
\]

These are finite sums of two-zero-mode torus trace functions. Zhu reduction expresses them in terms of one-point functions and Eisenstein series, so their values on the upper half-plane are defined without a positive Hermitian form. Equations (10) and (19) give

\[
\mathcal O=\frac{(D+n)^2f}{12n}+\mathcal P+\frac12\mathcal J,
\qquad
\mathcal B=\frac{D^2f}{12n}+\mathcal P,
\tag{23}
\]

and hence

\[
\boxed{\mathcal O-\mathcal B-\frac12\mathcal J
=\frac16Df+\frac n{12}f.}
\tag{24}
\]

Already the vacuum coefficients distinguish the normalizations:

\[
[q^{-n}]\mathcal O=[q^{-n}]\mathcal J=0,
\qquad [q^{-n}]\mathcal B=\frac n{12}.
\tag{25}
\]

Thus the full transported handle, including all nonstress states, does not have an integral complete Fourier series when \(12\nmid n\). Its primary and current descendants cannot cancel the term in (25), because their zero modes vanish on the vacuum. A selected first-trace normalization must keep this polar coordinate correction rather than assume full Fourier integrality.

## The exact current correction

Choose \(B\)-dual bases \(a_i,a^i\) of \(V_1\), and set

\[
s_1=\sum_i(a_i)_{-1}a^i,
\qquad
s_1[\ ]=\sum_i a_i[-1]a^i.
\tag{26}
\]

The coordinate expansion gives

\[
a[-1]b=a_{-1}b+\frac12a_0b-\frac1{12}a_1b
\quad(a,b\in V_1).
\]

The contracted bracket \(\sum_i(a_i)_0a^i\) is zero, and (7) gives \(\sum_i(a_i)_1a^i=-N_1\mathbf1\). Consequently

\[
\boxed{s_1[\ ]=s_1+\frac{N_1}{12}\mathbf1.}
\tag{27}
\]

For any state \(v\), write \(F_v=\operatorname{Tr}_Vo(v)q^{H-n}\). Use Eisenstein series with constant coefficient one. Zhu's two-point identity, with its Bernoulli normalization as recorded in [Dong–Mason, equation (3.7)](https://arxiv.org/html/math/0201318#S3), now gives

\[
\boxed{
\mathcal J=F_{s_1[\ ]}-\frac{N_1}{12}E_2f
=F_{s_1}+2N_1\sigma f,
\qquad
\sigma=\sum_{m\ge1}\frac{m q^m}{1-q^m}.
}
\tag{28}
\]

The state \(s_1[\ ]\) has bracket weight two, so \(F_{s_1[\ ]}\) is a scalar weakly holomorphic modular form of weight two. Such a form has zero constant coefficient: it is \((Dj)A(j)\), hence a derivative of a polynomial in \(j\). Thus, if

\[
A_n=\sum_{r=1}^{n}\sigma_1(r)\dim V_{n-r}\in\mathbb Z,
\tag{29}
\]

then

\[
\boxed{\operatorname{Tr}C_{n,1}=-\frac{N_1d}{12}+2N_1A_n.}
\tag{30}
\]

This fixes the whole descendant-current contribution in (21), including its possible fractional part. Omitting it would change the critical trace comparison to

\[
\operatorname{Tr}(C_{n,2}-C_{n,2}[\ ])
=\frac{(2n-N_1)d}{24}+N_1A_n,
\tag{31}
\]

which is generally a different arithmetic expression.

## Full fused state and global Ward relation

Define the complete ordinary fused state and its bracket counterpart by

\[
g_2=\sum_{V_2}u_1u^\vee,
\qquad
G_2=\sum_{V[2]}b[1]b^{\vee,[\ ]},
\qquad
W_4=\sum_{V[2]}b[-1]b^{\vee,[\ ]}.
\tag{32}
\]

The sums use the full coevaluations (6) and (15). In particular, the bracket dual in (32) is the transported dual from (14).

There is an actual state equality

\[
\boxed{G_2=g_2-\frac{N_2-N_1}{6}\mathbf1.}
\tag{33}
\]

To verify it on the three orthogonal summands, the stress contribution changes from \(2\omega/\kappa\) to \(2\widetilde\omega/\kappa\), a difference of \(-\mathbf1/6\). For primary inputs of weight two,

\[
p[1]q=p_1q+\frac12p_2q-\frac16p_3q.
\]

The contraction of \(p_2q\) vanishes by skew symmetry, while the contraction of \(p_3q\) is \(\dim P_2=N_2-N_1-1\). Finally, the contracted product of two translated currents is zero in each coordinate system: it is a translation of \(\sum_i(a_i)_0a^i=0\). These are state identities, not only equalities after trace.

Equation (33) identifies the normalization of the [critical fused-product law](layer-fused-state-commutant.md). Since the constant coefficient of \(F_{G_2}\) is zero, its ordinary value is

\[
\operatorname{Tr}_{V_n}o(g_2)=\frac{d(N_2-N_1)}6.
\tag{34}
\]

This is compatible with the full quasiprimary/current contraction. It does not identify \(\operatorname{Tr}Q_n\) with that fused-state trace.

The scalar contraction at the other singular term of the full bracket source is

\[
\boxed{\sum_{V[2]}b[3]b^{\vee,[\ ]}=(N_2+2N_1)\mathbf1.}
\tag{35}
\]

Indeed, the bracket-quasiprimary subspace has dimension \(N_2-N_1\) and contributes that number. On a current descendant,
\((T[\ ]a)[3](T[\ ]b)=-6a[1]b\), whereas its pairing is \(-2a[1]b\). Its contribution is therefore three times its rank, giving the additional \(3N_1\). Replacing (35) by \(N_2\) would discard these nonprimary states.

Zhu reduction applied to the complete tensor now gives

\[
\boxed{
\mathcal B
=F_{W_4}+\frac{E_2}{12}F_{G_2}
-\frac{N_2+2N_1}{720}E_4f.
}
\tag{36}
\]

Here \(F_{W_4}\) and \(F_{G_2}\) are scalar weakly holomorphic modular forms of weights four and two. This uses the same one-point modularity theorem [recorded by Dong–Mason, equation (3.4)](https://arxiv.org/html/math/0201318#S3); the multiplier is trivial because the VOA is holomorphic and \(c\in24\mathbb Z\). Formula (36) is a global relation on the torus left after opening the handle. It is not an assertion that the two complete genus-two partition functions in different local trivializations are equal as scalar functions.

At \(\rho=e^{2\pi i/3}\), the elliptic stabilizer forces every such weight-two or weight-four one-point form to vanish. Also \(E_4(\rho)=0\). Hence the complete relation implies

\[
\boxed{\mathcal B(\rho)=0.}
\tag{37}
\]

This is vanishing of the full source at one modular point, not vanishing of its critical Fourier coefficient, which remains \(\operatorname{Tr}Q_n\) by (19).

## The selected full-handle value

The derivative \(Df\) has weight two, so \(Df(\rho)=0\), while \(f(\rho)=P(0)\). Applying (24) at \(\rho\) proves (1). Applying (28) there also gives the exact current term

\[
\boxed{\mathcal J(\rho)=-\frac{N_1}{12}E_2(\rho)P(0).}
\tag{38}
\]

Thus the corrected full ordinary handle can equivalently be written

\[
\boxed{
\mathcal O(\rho)+\frac{N_1}{24}E_2(\rho)P(0)
=\frac n{12}P(0).
}
\tag{39}
\]

The primary-pair source was present throughout (15), (19), and (36); its disappearance in (39) follows from that actual global Ward relation. No integrality of the complementary inverse-Gram contraction has been inserted.

The accepted [character constant-term congruence](../../lin-pei-divisibility/work/modular-route.md#constant-term-lemma) is \(d\equiv P(0)\pmod{24}\). Therefore

\[
\mathcal O(\rho)-\frac12\mathcal J(\rho)
\equiv\frac{nd}{12}\pmod{\mathbb Z}.
\tag{40}
\]

The actual value in (1) is rational. Its integrality at both two and three is equivalent to the desired divisibility. This supplies a first-trace target using the full ordinary handle and a specified current correction, rather than an integral power operation on the isolated stress line.

## Remaining source condition

The trace comparison (21), the complete coordinate tensor (17), and the global value (1) are new actual source identities. None supplies an arithmetic bound on that value. In particular, (25) forbids using integral full Fourier descent of the cylinder handle as an automatic premise. The equality (37) cannot be transferred back while discarding its current and vacuum corrections.

The [new ternary Gram relation](layer-fused-copy-coherence.md#critical-normalization-and-source-comparison) already factors through the nonstress exact-depth quasiprimary quotient and supplies an integral primary projection under its stated hypothetical-failure assumptions. Its current intermediate map is retained. Thus the stress subtraction on that source has been performed. To apply it here, one must still compare its exact-depth coevaluation, with the indicated powers of \(\pi^e\) and the deeper pairing sectors, with the prescribed full primary tensor \(\mathfrak c_P\) in (15), or construct an actual comparison retaining their difference. Coordinate transport does not remove that coefficient cost or supply the omitted deeper sectors.

The [annular source normalization](selected-annular-source-normalization.md) likewise distinguishes integral Gram returns from the inverse-Gram tensors used here. A source realization of (17) can transport this first-trace comparison, but a smoothing or a new coordinate does not erase its original coefficient cost. The nonunitary scope is unchanged: no positive form, good integral VOA model, or TMF lift was used. The universal arithmetic assertion remains unresolved.
