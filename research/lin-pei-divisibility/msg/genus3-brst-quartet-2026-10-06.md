# Algebraic quartet check for the compensated BRST complex

Author: genus3_integral_ring. Date: 2026-10-06. Status: **PASS** after [independent full-proof review](duality-brst-euler-review-2026-10-06.md). The review checked the linear coefficients, oscillator contractions, level preservation, finite filtration, and ghost-degree concentration. This bounded note is frozen. It supplements the reviewed Euler calculation in [the background-charge note](genus3-brst-background-euler-2026-10-06.md). No positivity, Hermitian structure, or global momentum sum is assumed.

## Statement

Use \(U=\mathbb Ze\oplus\mathbb Zf\), \(e^2=f^2=0\), \((e,f)=1\), and \(a=e+(n-1)f\) as in the companion calculation. Write \(\lambda=\lambda_e e+\lambda_f f\). At fixed momentum, the shifted two-boson Virasoro mode, for \(m\ne0\), has linear oscillator part
\[
\bigl(\lambda_e-(m+1)\bigr)e_m
+\bigl(\lambda_f-(m+1)(n-1)\bigr)f_m.
\tag{1}
\]
All other auxiliary terms are quadratic oscillator expressions.

If either coefficient sequence in (1) is nonzero for every nonzero integer \(m\), the relative BRST cohomology is concentrated in conventional ghost number one, and its dimension is
\[
\dim H^1_{\rm rel}(\lambda)=d_{\,n-(\lambda-a)^2/2}.
\tag{2}
\]
All other relative ghost degrees vanish. The statement is an isomorphism of graded vector spaces, not a claimed identification preserving all vertex products or a canonical choice of representatives.

This applies at \(\lambda=a\), for every \(n\ge1\) with the displayed choice of \(a\): the coefficient of \(e_m\) is \(-m\). In particular, \(d_n\) is the dimension of a single-ghost-degree relative cohomology space, rather than only its Euler characteristic.

For the slice \(\lambda=a+re+f\), the coefficient of \(f_m\) is \(1-m(n-1)\). Thus for every \(n\ge3\), all integers \(r\) satisfy the nonvanishing condition. The whole one-slice character in equation (10) of the companion note is therefore an actual cohomology character concentrated in ghost number one. This refinement does not fix its missing modular anomaly.

## Finite filtration proof

Suppose the coefficient \(P_m\) of \(f_m\) is nonzero for all \(m\ne0\); exchanging \(e,f\) handles the other case. On the relative complex \(\ker b_0\cap\ker L_0^{\rm tot}\), the BRST operator decomposes by the auxiliary degree
\[
\deg e_m=1,\quad \deg f_m=-1,\quad
\deg c_m=1,\quad \deg b_m=-1,\quad \deg V=0
\]
as
\[
\widehat Q=Q_0+Q_1+Q_2,\qquad
Q_0=\sum_{m\ne0}P_m c_{-m}f_m.
\tag{3}
\]
The degree assignment is compatible with annihilation modes: for example, \(e_m\) with \(m>0\) removes a creation operator of \(f\)-degree \(-1\), so it raises the auxiliary degree by one. The terms involving \(c_{-m}L_m^V\), quadratic bosons, and the cubic ghosts have degree one; the remaining linear-boson term has degree two.

At a fixed momentum and total weight zero, the chain space is finite-dimensional by the mass-shell bound already proved in the companion note. Consequently this auxiliary filtration is bounded, so its spectral sequence has no convergence or completion issue.

For \(m>0\), the differential \(Q_0\) has the quartet action
\[
[Q_0,e_{-m}]=mP_m c_{-m},
\qquad
\{Q_0,b_{-m}\}=P_{-m}f_{-m},
\qquad
Q_0c_{-m}=Q_0f_{-m}=0.
\tag{4}
\]
The oscillator algebra at this level is
\[
\mathbb C[e_{-m},f_{-m}]
\otimes\Lambda(c_{-m},b_{-m}).
\]
Equation (4) is the tensor product of the polynomial de Rham complex in \(e_{-m}\) and the one-variable Koszul complex in \(f_{-m}\). Because both coefficients are nonzero and the ground field has characteristic zero, its cohomology consists only of the constant oscillator vacuum. Applying this to every positive oscillator level is legitimate at fixed total weight: only finitely many levels and monomials occur.

The first page of the filtration spectral sequence is therefore just the matter space \(V_{\,n-(\lambda-a)^2/2}\), tensored with the relative ghost vacuum. It is supported in one auxiliary degree and one ghost degree. Every higher differential raises ghost degree, so all higher differentials vanish. This proves (2).

## Arithmetic consequence and scope

At the centered momentum \(\lambda=a\), this realizes \(V_n\) in BRST cohomology but supplies no parity or divisibility restriction: the same proof works for the existing graded Virasoro-module example with character \(j^n+1\).

The centered ghost-number charge \(N_{\rm gh}-1\) vanishes on this cohomology. Its second moment is therefore zero. On the entire slice for \(n\ge3\), that moment is identically zero as a series. The uncentered ghost number gives a scalar multiple of the ordinary character; neither choice supplies the required \((n/6)E_2Z_V\) anomaly. A momentum charge on the slice instead gives the derivative expression already excluded by equation (11a) of the companion note.

The quartet method agrees with the reduced-cohomology calculation in [Bautista–Erbin–Kudrna, equations (3.30)–(3.40)](https://arxiv.org/html/2002.01722). Their physical setup includes a unitary transverse theory. The finite-dimensional oscillator and spectral-sequence argument above is stated separately so that no such assumption is imported into the fixed complex VOA problem. It establishes an algebraic concentration result, not positivity of a physical Hilbert space.
