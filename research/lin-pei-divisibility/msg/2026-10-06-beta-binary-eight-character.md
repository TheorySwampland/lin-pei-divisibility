# Binary eight-space character count

This is a bounded symbolic calculation in a plus-type nondegenerate quadratic space \((A,q)\cong\mathbb F_2^8\). Write \(B(x,y)=q(x+y)+q(x)+q(y)\) for its polar form. No VOA phase, lattice classification, or numerical certificate is used. The Markdown style skill is applied.

## Vector and plane count

Choose hyperbolic coordinates \(A=\mathbb F_2^4\oplus\mathbb F_2^4\), \(q(x,y)=x\cdot y\). For \(x=0\) every \(y\) is singular, while each nonzero \(x\) has eight orthogonal choices of \(y\). Therefore

\[
\boxed{\#q^{-1}(0)=16+15\cdot8=136,\qquad
\#q^{-1}(1)=120.}
\tag{1}
\]

Zero is included in the first count. The associated Gauss sums satisfy

\[
G(t):=\sum_{w\in A}(-1)^{q(w)+B(t,w)}
=16(-1)^{q(t)}.
\tag{2}
\]

Indeed \(G(0)=136-120=16\), and translation by \(t\) proves (2).

For a nonzero singular \(u\), the hyperplane \(u^\perp\) has 128 vectors and

\[
\sum_{w\in u^\perp}(-1)^{q(w)}
=\frac{G(0)+G(u)}2=16.
\]

It therefore contains 72 singular and 56 anisotropic vectors. Choosing an ordered independent singular orthogonal pair and dividing by \(|\operatorname{GL}_2(\mathbb F_2)|=6\) gives

\[
\boxed{\#\{\text{totally singular two-planes}\}
=\frac{135(72-2)}6=1575.}
\tag{3}
\]

The two excluded vectors are \(0,u\). All polar-isotropic two-planes, without imposing \(q=0\), number

\[
\frac{255(128-2)}6=5355.
\]

On a polar-isotropic plane the quadratic form is linear. If it is nonzero, that plane has exactly one nonzero singular vector and two anisotropic vectors. Hence

\[
\boxed{\#\{U:\dim U=2,\ B|_U=0,\ q|_U\ne0\}
=5355-1575=3780
=\frac{135\cdot56}{2}.}
\tag{4}
\]

In the last count the singular vector is unique, and either anisotropic vector gives the same plane.

## Fixed anisotropic vector

Fix \(v\in A\) with \(q(v)=1\), and put \(W=v^\perp\). Nondegeneracy of the ambient polar form gives

\[
\dim W=7,\qquad
\operatorname{rad}(B|_W)=\langle v\rangle.
\]

For every \(w\in W\),

\[
\boxed{q(w+v)=q(w)+1.}
\tag{5}
\]

Thus the 64 pairs \(\{w,w+v\}\) each contain one vector of each quadratic value. In particular \(W\) contains 64 singular vectors, including zero, and 64 anisotropic vectors, including \(v\).

The quotient \(W/\langle v\rangle\) is a nondegenerate symplectic six-space. The quadratic form \(q\) does not descend: its values differ on the two representatives of every quotient class. Each class has exactly one singular representative and exactly one anisotropic representative.

Every polar-isotropic two-plane containing \(v\) corresponds to a nonzero vector of \(W/\langle v\rangle\). Consequently there are 63 such planes, all with nonzero quadratic restriction. This gives the independent check
\(120\cdot63/2=3780\) for (4).

## Conditional character sum

Let \(\ell:W\to\mathbb F_2\) be linear, and define

\[
S_\varepsilon(\ell)=
\sum_{\substack{w\in W\\q(w)=\varepsilon}}
(-1)^{\ell(w)},\qquad \varepsilon\in\mathbb F_2.
\]

Every such functional has the form
\(\ell(w)=B(t,w)\), with \(t\) unique modulo \(\langle v\rangle\). Pairing as in (5) gives

\[
S_1(\ell)=(-1)^{\ell(v)}S_0(\ell).
\tag{6}
\]

The unrestricted character sum is 128 if \(\ell=0\), and zero otherwise. Hence \(\ell(v)=0\) gives \(S_0=S_1=64\) for the zero functional and \(S_0=S_1=0\) for every nonzero functional vanishing on \(v\).

For the other case, use (2):

\[
\begin{aligned}
D(t)&:=\sum_{w\in W}(-1)^{q(w)+B(t,w)}\\
&=\frac{G(t)+G(t+v)}2
=8\left((-1)^{q(t)}+(-1)^{q(t+v)}\right).
\end{aligned}
\]

If \(\ell(v)=B(t,v)=1\), then
\(q(t+v)=q(t)+q(v)+B(t,v)=q(t)\).
The sign is consequently independent of the representative \(t\). Since \(D(t)=S_0-S_1\), equation (6) gives the complete answer

\[
\boxed{
S_\varepsilon(\ell)=
\begin{cases}
64,&\ell=0\text{ on }W,\\
0,&\ell\ne0\text{ on }W,\ \ell(v)=0,\\
8(-1)^{\varepsilon+q(t)},&
\ell(v)=1,\ \ell=B(t,-)|_W.
\end{cases}}
\tag{7}
\]

For \(\ell(v)=1\), the function \(q+\ell\) does descend to \(W/\langle v\rangle\). It is a quadratic refinement of the quotient symplectic form, with Gauss sum

\[
\sum_{\bar w\in W/\langle v\rangle}
(-1)^{(q+\ell)(\bar w)}
=8(-1)^{q(t)}.
\tag{8}
\]

Thus these refinements have plus or minus type according as \(q(t)\) is zero or one. Among the 64 functionals with \(\ell(v)=1\), there are
\((136-64)/2=36\) with sign \(+8\), and
\((120-64)/2=28\) with sign \(-8\).
The remaining 64 functionals comprise the zero functional and 63 nonzero functionals vanishing on \(v\).

If the endpoints \(0,v\) are omitted, the exact adjustments are

\[
\sum_{\substack{w\in W\setminus\{0\}\\q(w)=0}}(-1)^{\ell(w)}
=S_0(\ell)-1,
\qquad
\sum_{\substack{w\in W\setminus\{v\}\\q(w)=1}}(-1)^{\ell(w)}
=S_1(\ell)-(-1)^{\ell(v)}.
\tag{9}
\]

These distinguish the 63 nonzero singular vectors from the 64 anisotropic vectors before removal of \(v\).

## Review

The author independently derived all counts and the complete character formula. One focused reviewer, with no child, independently obtained (1)–(8), including the non-descent of \(q\), the descent of \(q+\ell\) precisely when \(\ell(v)=1\), and the representative-independent sign in (7). That reviewer then freshly read this complete saved note and passed all nine equations, the \(36/28\) sign distribution, and both endpoint corrections without change. The author read back the entire saved note. Final saved-source review: **PASS**. No earlier file was edited.
