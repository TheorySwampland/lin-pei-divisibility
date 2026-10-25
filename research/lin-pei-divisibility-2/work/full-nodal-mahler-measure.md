# Full nodal Mahler measure

Author derivation, 2026-10-25, continuing from clean `4863939`. The [entry](../ENTRY.md) was reread in full. This note computes the second-descendant map on every divided negative-coordinate state. The answer is a finite shift operator of norm at most one on continuous functions on \(\mathbb Z_3\). Consequently the entire three-character correction through \(Q^2\), including a nonzero constant correction, has an equivalent description by three bounded integral measures whenever it descends to the actual lattice.

The inputs are the [full nodal character lift](full-nodal-character-lift.md), [Mahler order and first-descendant operator](nodal-mahler-measure.md), and [actual projected lattice duality](stress-projection-glue.md). The actual kernel condition remains additional. The calculation is uniform in all state weights; it is not a finite weight scan or a new finite-support moment proposal.

## The second-descendant map

Use \(c=24n\), \(\kappa=c/2=12n\), \(\nu=n/12\), and \(3\nmid n\). Let \(T_j(a)(x)\) be the trace of \(o(a)\) on level \(j\) of the universal Verma module with highest weight \(x\). Write

\[
P=T_0,\qquad \mathcal F=T_1,\qquad \mathcal F_2=T_2,
\qquad R_2=\mathcal F_2-\mathcal F-P.
\tag{1}
\]

The second coefficient of the normalized Verma kernel is

\[
G(a)(x)=R_2(a)(x)-R_2(a)(0).
\tag{2}
\]

This is the map \(G\) in the full nodal lift. No inverse Gram matrix is part of its definition. Put

\[
w_m=\frac{L_{-2}^{\,m}\mathbf1}{m!},\qquad
b_m(x)=P(w_m)(x)=(-2)^m\binom{-x/2}{m},
\qquad \sigma(b_m)=w_m.
\tag{3}
\]

The actual coordinate action gives \(w_m\in A\) for every \(m\). The \(b_m\) form the integral order

\[
\mathscr D=\{p\in F[x]:p(z)\in\widehat S\text{ for every }z\in\mathbb Z_3\},
\qquad \mathscr D_+=\mathscr D\cap xF[x].
\tag{4}
\]

Here \(S\) is the standing coefficient DVR, \(F\) its fraction field, and hats denote completion.

## The finite shift formula

For every integer \(j\), define

\[
(\tau_jp)(x)=p(x+j).
\tag{5}
\]

Define an operator on polynomials by

\[
\mathcal R_2=\sum_{j=-2}^{4}a_j(x)\tau_j,
\tag{6}
\]

where the seven coefficients are

\[
\begin{array}{c|l}
j&8a_j(x)\\ \hline
-2&\kappa+4x^2-3x\\
-1&-8x^2\\
0&-\kappa-4x^2+21x\\
1&16(x^2-1)\\
2&8-\kappa-4x^2-33x\\
3&8(1-x^2)\\
4&\kappa+4x^2+15x
\end{array}
\tag{7}
\]

**Second-descendant theorem.** For every polynomial \(p\in F[x]\),

\[
\boxed{
R_2\sigma(p)=\mathcal R_2p,
\qquad
G\sigma(p)=\mathcal R_2p-(\mathcal R_2p)(0).
}
\tag{8}
\]

In particular,

\[
\mathcal R_2(1)=0,\qquad
\mathcal R_2(x)=3,\qquad
\mathcal R_2(b_2)=9x+\kappa+\frac{17}{2}.
\tag{9}
\]

Thus \(G(\omega)=0\) and \(G(w_2)=9x\). Since \(L_{-2}^2\mathbf1=2w_2\), the latter agrees with the normalization \(G(L_{-2}^2\mathbf1)=18x\) in the full nodal lift.

Every coefficient in (7) belongs to \(S[x]\), and translations by integers preserve \(\mathbb Z_3\). Therefore both operators in (8) extend continuously to \(C(\mathbb Z_3,\widehat S)\), with norm at most one. In particular,

\[
\boxed{G\sigma(\mathscr D_+)\subseteq\mathscr D_+.}
\tag{10}
\]

The finite shift formula proves boundedness directly. No bound on Gram denominators, no choice of support, and no conformal cutoff is needed.

## A uniform trace recurrence

Here is a derivation of (8). For a homogeneous state \(v\) of weight \(d\), the zero-mode iterate identity and finite trace cyclicity give

\[
\begin{aligned}
P(L_{-2}v)&=(x+d)P(v),\\
\mathcal F(L_{-2}v)
&=(x+d+1)\mathcal F(v)+2dP(v)+P(L_1v),\\
\mathcal F_2(L_{-2}v)
&=(x+d+2)\mathcal F_2(v)
 +2d\mathcal F(v)+\mathcal F(L_1v)\\
&\quad+6dP(v)+3P(L_1v)+2P(L_2v)
 +\sum_{j\ge3}(-1)^jP(L_jv).
\end{aligned}
\tag{11}
\]

Each sum is finite. To see the last two identities without a Gram inverse, use \(\omega*v=L_{-2}v+2Tv+dv\) and the following trace form of its mode iterate on level \(N\):

\[
\begin{aligned}
T_N(\omega*v)
={}&(x+N)T_N(v)\\
&+\sum_{r=1}^{N}
\operatorname{Tr}_{N-r}
\bigl(v_{d-1+r}L_{-r}+L_rv_{d-1-r}\bigr).
\end{aligned}
\tag{12}
\]

The finite binomial sum in the Zhu product has coefficient one for each displayed lowering and raising pair. Rectangular trace cyclicity moves the pair to level \(N-r\). For \(N=1\), the two commutators give \(2dP(v)+P(L_1v)\). For \(N=2\), the \(r=1\) pair contributes

\[
2d\mathcal F(v)+\mathcal F(L_1v)+2dP(v)+P(L_1v).
\]

The \(r=2\) pair contributes

\[
4dP(v)+2P(L_1v)+2P(L_2v)
 +\sum_{j\ge3}(-1)^jP(L_jv).
\]

Finally \(T_N(Tv)=-dT_N(v)\). These formulas prove (11) for every rational state input.

Introduce the formal flow parameter \(s\), put \(y=1-2s\), and use generating series

\[
\begin{aligned}
p(s)&=\sum_{m\ge0}b_m(x)s^m=y^{-x/2},\\
q(s)&=\sum_{m\ge0}P(L_1w_m)s^m,\\
q_{11}(s)&=\sum_{m\ge0}P(L_1^2w_m)s^m,\\
q_2(s)&=\sum_{m\ge0}P(L_2w_m)s^m,\\
C(s)&=\sum_{m\ge0}\sum_{j\ge1}(-1)^jP(L_jw_m)s^m,\\
f(s)&=\sum_{m\ge0}\mathcal F(w_m)s^m,\\
t(s)&=\sum_{m\ge0}\mathcal F_2(w_m)s^m.
\end{aligned}
\tag{13}
\]

The inner sum defining \(C\) is finite in each coefficient. Virasoro commutators and (11) give the formal differential system

\[
\begin{aligned}
yq'-(x-1)q&=-6sp',\\
yq_{11}'-(x-2)q_{11}&=12sp'-6(2sq'-q),\\
yq_2'-(x-2)q_2&=8sp'+\kappa p,\\
yC'-(x+4)C&=14sp'+\kappa p,\\
yf'-(x+1)f&=4sp'+q,\\
yt'-(x+2)t&=4sf'+d_1+12sp'+4q+q_2+C,
\end{aligned}
\tag{14}
\]

where, with \(N=s\partial_s\),

\[
d_1(s)=\sum_m\mathcal F(L_1w_m)s^m
=q+\frac1x(N-1)\bigl((2N-1)q+q_{11}\bigr).
\tag{15}
\]

The division by \(x\) cancels in the polynomial coefficients, by the first-descendant identity. The initial values are \(p(0)=f(0)=1\), \(t(0)=2\), and \(q(0)=q_{11}(0)=q_2(0)=C(0)=0\).

For the fourth equation in (14), put \(c_j(s)=\sum_mP(L_jw_m)s^m\). Their recurrences are

\[
yc_j'-(x-j)c_j=(j+2)c_{j-2}+\delta_{j,2}\kappa p,
\quad c_{-1}=-2sp',\quad c_0=2sp'.
\]

In the alternating sum over \(j\ge1\), the terms involving \(j c_j\) cancel, leaving the stated coefficient \(14\). This step retains every positive Virasoro mode; it does not truncate the state weight.

For example, the solutions needed in the last equation include

\[
\begin{aligned}
\frac qp&=x(3-y^{-1}-2y^{1/2}),\\
\frac{q_2}p&=x(y^{-1}-2+y)+\frac\kappa2(1-y),\\
\frac Cp&=\frac{7x+\kappa}{4y^2}-\frac{7x}{2y}+\frac{7x-\kappa}{4},\\
\frac fp&=xy^{-1}-x+(1-x)y^{-1/2}+xy^{1/2}.
\end{aligned}
\tag{16}
\]

Solving the remaining two equations, or substituting into (14), gives

\[
\boxed{
t(s)-f(s)-p(s)
=p(s)\sum_{j=-2}^{4}a_j(x)y^{-j/2}.
}
\tag{17}
\]

Since \(p(s)y^{-j/2}=\sum_m b_m(x+j)s^m\), equation (17) is precisely (8). All the formulas are identities of formal series over \(F[x]\), with the square root normalized by \(y^{1/2}=1+O(s)\). The accompanying [symbolic certificate](full-nodal-mahler-certificate.py) checks the finite differential identities in (14)–(17) and the normalizations (9), rather than sampling state weights.

## The full measure formulation

Let

\[
\mathcal K=(\pi(A+C))_{>0},\qquad
\beta=\nu(\mathcal E-\mathcal P_2)\pmod S.
\tag{18}
\]

The actual character construction from the full nodal lift is

\[
\ell_0=\chi_0P,\qquad
\ell_1=\chi_0D+\chi_1P,\qquad
\ell_2=\chi_0G+\chi_1D+\chi_2P-\nu\mathcal E,
\tag{19}
\]

with \(S\)-linear characters on \(xF[x]\) and values in \(F/S\). Suppose these three functionals annihilate \(\mathcal K\). Test them successively on the actual states \(\sigma(\mathscr D_+)\).

First, \(\chi_0\) annihilates \(\mathscr D_+\), so the completed-character and Mahler theorem gives a unique mass-zero bounded integral measure \(\eta_0\) representing it. Second, \(D\sigma(\mathscr D_+)\subseteq\mathscr D_+\), so \(\chi_0D\sigma=0\); the next equation says that \(\chi_1\) also comes from a mass-zero bounded integral measure \(\eta_1\). Finally, (10) makes \(\chi_0G\sigma=0\), and the same first-descendant property makes \(\chi_1D\sigma=0\). The exact divided-state trace formula from the Mahler note says

\[
\nu(\mathcal E-\mathcal P_2)\sigma(\mathscr D_+)\subseteq S.
\]

Thus \(\chi_2-\nu\mathcal P_2\) annihilates \(\mathscr D_+\) and gives a third mass-zero bounded integral measure \(\eta_2\).

Consequently every descending three-character jet has exactly the form

\[
\boxed{
\begin{aligned}
\ell_0&=\eta_0P,\\
\ell_1&=\eta_0D+\eta_1P,\\
\ell_2&=\eta_0G+\eta_1D+\eta_2P-\beta,
\end{aligned}}
\tag{20}
\]

where each \(\eta_i\) is an integral \(\widehat S\)-valued bounded measure on \(\mathbb Z_3\) with mass zero. Evaluation on finite polynomials is reduced using \(F/S\simeq\widehat F/\widehat S\). No enlargement of the actual linking module is made.

Conversely, any three such measures give characters in (19), and all divided-coordinate section tests hold automatically. The full actual descent condition is still

\[
\begin{aligned}
\eta_0(Pk)&=0,\\
\eta_0(Dk)+\eta_1(Pk)&=0,\\
\eta_0(Gk)+\eta_1(Dk)+\eta_2(Pk)&=\beta(k)
\qquad(k\in\mathcal K),
\end{aligned}
\tag{21}
\]

with values in \(F/S\). Equivalently it is the actual secondary-kernel criterion proved in the full nodal lift. If that criterion holds, (20) represents actual completed \(H_I\)-corrections on every input, through \(Q^2\), including the constant coefficient. Its verification on the entire projected lattice is not supplied by the bounded operator theorem.

The result identifies the full measure space for this character ansatz and removes a boundedness question that could otherwise obstruct its use. It does not prove source vanishing on the secondary kernel, and it does not exclude additional integral torsion functionals outside the character ansatz.
