# Candidate explicit complex cubical phase

Status: new calculation for urgent independent review. It uses the specified-lift HKR recipe in [the cubical message](modular-cubical-hkr-formula-2026-10-06.md). The general real code may have odd multiplicities, so the final extension to that case is not asserted.

## Theta transition

Use the odd theta frame with transition

\[
\theta(z+m+n\tau)=(-1)^{m+n}
\exp(-\pi i n^2\tau-2\pi i nz)\theta(z).
\tag{1}
\]

At a character pair $(g,h)$, represent a sign character $\alpha$ by $z_\alpha=(a_\alpha+b_\alpha\tau)/2$, where $a_\alpha=\alpha(g)$ and $b_\alpha=\alpha(h)$ are zero or one. For the canonical cube $C(\alpha,\beta,\gamma)=(1-\alpha)(1-\beta)(1-\gamma)$, replace the sums of these half-period representatives by the representative of the product character. The carries in (1) give the cubical scalar

\[
(-1)^{\kappa_{\alpha\beta\gamma}(g,h)}
\exp(-\pi i\tau b_\alpha b_\beta b_\gamma),
\tag{2}
\]

where

\[
\kappa_{\alpha\beta\gamma}(g,h)
=a_\alpha b_\beta b_\gamma
+b_\alpha a_\beta b_\gamma
+b_\alpha b_\beta a_\gamma\pmod2.
\tag{3}
\]

For an explicit check, the transition sign for a subset $S$ is $M_S+N_S+N_S a_{\oplus S}$, with $M_S=\lfloor\sum_Sa/2\rfloor$ and $N_S=\lfloor\sum_Sb/2\rfloor$. Adding the three pair exponents and the triple exponent cancels the pure $M$ and $N$ terms and leaves (3). The $\tau$ exponent is the three pair $N^2+Nb_{\oplus S}$ contributions minus the triple contribution, equal to $b_\alpha b_\beta b_\gamma$.

These are transitions of the ideal-line frames, so they remain meaningful at a zero theta value: the local generator of the ideal is still a nonzero frame. They are not obtained by dividing numerical zeros.

## Representation formula

Let $W=\sum_p q_pp$ be an actual complex sign representation, whose underlying real representation is triply even of rank $r=2N\equiv0\pmod{16}$, with $p(t)=1$. Choose a cube expression $W-N=\sum_a n_aC_a$ and define

\[
k(g,h)=\sum_a n_a\kappa_a(g,h)\pmod2.
\tag{4}
\]

The total exponential in (2) is $\exp(\pi i\tau w_W(h)/4)$, because the negative-weight function of a cube is $-4b_\alpha b_\beta b_\gamma$. This cancels the exponential from the theta half-period values. At a nonzero Euler pair, the three nontrivial complex character multiplicities are divisible by four: their pair sums are divisible by four and their total is divisible by eight. Hence the residual factor $i^{q_{01}}$ is one. The resulting Euler sign is therefore $(-1)^{k(g,h)}$, with the common scalar theta magnitudes already fixed in the frozen normalization.

## Exact finite law

Put

\[
M(x,y,z)=\sum_pq_p p(x)p(y)p(z),
\qquad Q(x)=w_W(x)/4\pmod2.
\]

The complex weights are divisible by four and pair intersections are even. Therefore $M$ is alternating and $M(t,x,y)=0$. Directly from (3) and the cube expression,

\[
k(g,h+h')+k(g,h)+k(g,h')=M(g,h,h'),
\tag{5}
\]

\[
k(g+h,u)=k(g,u)+k(h,u),\qquad k(g,g)=Q(g),
\tag{6}
\]

\[
k(g,h)+k(h,g)=Q(g+h)+Q(g)+Q(h).
\tag{7}
\]

In particular $\lambda(u)=k(t,u)=k(u,t)$ is linear and $\lambda(t)=0$. Choose an alternating bilinear form $A$ with $A(t,u)=\lambda(u)$, and change the specified complex lift by its discrete-torsion class. Then $k'=k+A$ has $k'(t,u)=k'(u,t)=0$. The affine shift simplifies exactly:

\[
k'(t+\beta,t+u)=k'(\beta,u).
\tag{8}
\]

## Comparison in a paired coordinate order

Order the real coordinates by the complex two-planes. In a block of $2q_p$ equal sign characters the ordered fermion cocycle contributes $\binom{2q_p}{2}\equiv q_p$. Cross-block contributions are even. Thus

\[
E(\beta u,\beta v)=M(\beta,u,v),
\]

and the actual overlap correction is

\[
E(\beta u,\delta u)+|\beta\delta u|/2
=M(\beta,\delta,u)+M(\beta,\delta,u)=0.
\tag{9}
\]

Equations (5)–(6) therefore say that $t_\beta(u)=k'(\beta,u)$ obeys precisely the actual row polarization and fusion law. Also

\[
|\beta|/8+t_\beta(t+\beta)
=Q(\beta)+k'(\beta,\beta)=0.
\]

It has the normalized vacuum row. Hence, if the theta-frame transition calculation and its conventions are correct, this normalized specified String choice gives an actual Clifford singular section for every globally complex coordinate representation. The proof uses the algebraic HKR formula before passing to theta frames.

This is stronger than the naive antisymmetrization of an arbitrary integral $c_2$ primitive: the cubical frame transitions specify the gauge. It still does not prove that the phases extracted using separate complex structures on all rank-four subgroups glue to full Clifford rows for a general real representation. At vanishing Euler terms one must compare the ideal/Thom frames, not merely the scalar zero. That is the remaining global step.
