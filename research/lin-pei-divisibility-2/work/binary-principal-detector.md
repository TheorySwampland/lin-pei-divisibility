# Binary principal detector

This note proves a finite algebra statement for the current-normalization route. It uses neither a grading on the original local algebra nor a torus that lifts to the VOA. The argument was developed in the batch-22 trace-orthogonality branch with its finite-differential-operator subagent. Its application to the holomorphic VOA question uses [principal-direction normalization](current-principal-normalization.md). The later [maximal-torus detector theorem](maximal-torus-detector.md) closes the VOA weight-two case in arbitrary embedding dimension using the additional actual low-weight mode tensors. The standalone finite-algebra argument below is retained as a separate result.

## Statement

Let $B$ be a finite-dimensional commutative local Frobenius algebra over $\mathbb C$, with maximal ideal $\mathfrak m$, residue character $\epsilon$, and embedding dimension

$$
\dim_{\mathbb C}\mathfrak m/\mathfrak m^2=2.
$$

Suppose $F:B\to B$ is linear, $F(1)=0$, and

$$
\Pi(a,b)=aF(b)+bF(a)-F(ab)
$$

is a symmetric biderivation. Write $D_a(b)=\Pi(a,b)$. Suppose the tangent functional

$$
\ell:\mathfrak m/\mathfrak m^2\longrightarrow\mathbb C,
\qquad \ell(\bar a)=\epsilon F(a)
$$

is nonzero. Then there is $a\in\mathfrak m$ such that

$$
F(a)\in B^\times,
\qquad
\Pi(a,a)=av,
\qquad
v\in B^\times.
$$

Thus a unit detector can be chosen with a principal stable direction. The same conclusion in embedding dimension one is immediate: a generator $a$ satisfies $D_a(a)\in(a)$, and the trace identity below makes the coefficient a unit.

For the VOA application, take $B=H_0$ and $F=f_1|_B$ for an actual weight-two state $f$. The biderivation is the action of $(a_0f)_0$. The argument changes $a$ within $B$ and retains the original actual state $f$.

## Trace character

Every derivation of $B$ preserves $\mathfrak m$. The product formula therefore gives

$$
F(\mathfrak m^j)\subseteq\mathfrak m^{j-1},
\qquad
\epsilon F(\mathfrak m^2)=0,
\qquad
\Pi(\mathfrak m^i,\mathfrak m^j)
\subseteq\mathfrak m^{i+j-1}
\quad(i,j\ge1).
$$

Let $\chi(D)$ be the scalar by which a derivation $D$ acts on the one-dimensional socle of $B$. Then

$$
\operatorname{Tr}_B D=\frac{\dim B}{2}\chi(D).
$$

Indeed, choose a Frobenius functional $\lambda$. There is a unique $c_D\in B$ such that $\lambda(Dz)=\lambda(c_Dz)$ for all $z$. Relative to $\lambda(ab)$, the adjoint of $D$ is $M_{c_D}-D$. Evaluation on the socle gives $\epsilon(c_D)=\chi(D)$, and taking traces gives the formula.

The operator identity

$$
[F,M_a]=M_{F(a)}-D_a
$$

now yields

$$
\chi(D_a)=2\epsilon F(a)=2\ell(\bar a).
\tag{1}
$$

Let $W=\mathfrak m/\mathfrak m^2$ and let $\mathfrak g\subseteq\mathfrak{gl}(W)$ be the image of $\operatorname{Der}(B)$. This is the Lie algebra of the algebraic image of $\operatorname{Aut}(B)$ on $W$. A derivation acting trivially on $W$ strictly raises the $\mathfrak m$-adic filtration, hence is nilpotent on $B$ and has zero socle character. Consequently $\chi$ descends to $\mathfrak g$.

The leading part of $\Pi$ is a symmetric bilinear map

$$
S:\operatorname{Sym}^2W\longrightarrow W,
\qquad S_a\in\mathfrak g,
\qquad \chi(S_a)=2\ell(a).
\tag{2}
$$

## Tangent Lie algebra

The algebra $\mathfrak g$ is solvable. Otherwise its Levi subalgebra contains $\mathfrak{sl}_2$ acting in the defining two-dimensional representation on $W$. Every graded piece

$$
A_j=\mathfrak m^j/\mathfrak m^{j+1}
$$

is a quotient of $\operatorname{Sym}^jW$. Since that $\mathfrak{sl}_2$-module is irreducible, each nonzero $A_j$ has dimension $j+1$. If $s\ge1$ is the largest index with $\mathfrak m^s\ne0$, this makes the subspace $\mathfrak m^s\subseteq\operatorname{Soc}(B)$ have dimension $s+1\ge2$, a contradiction.

Triangularize the algebraic solvable Lie algebra. In suitable coordinates $x,y$ on $W$,

$$
\mathfrak g=\mathfrak t\ltimes\mathfrak u,
\qquad
\mathfrak t\text{ diagonal},
\qquad
\mathfrak u\subseteq\mathbb C N,
\qquad
N(x)=y,\quad N(y)=0.
$$

The toral rank is zero, one, or two. Rank zero is incompatible with (2), because every element is nilpotent and has zero socle character.

### Rank two

A rank-two torus in the tangent image lifts to a torus in $\operatorname{Aut}(B)$: the kernel of the action on $W$ is unipotent. Choose torus eigenvector generators lifting $x,y$. Their two characters are independent, so every monomial has its own character and the defining ideal is monomial. A finite local monomial algebra in two variables with one-dimensional socle has a rectangular staircase. Thus

$$
B\cong\mathbb C[x,y]/(x^p,y^q),
\qquad p,q\ge2.
$$

Every derivation preserves both coordinate ideals. For example,

$$
0=D(x^p)=p x^{p-1}D(x),
\qquad
\operatorname{Ann}_B(x^{p-1})=(x),
$$

so $D(x)\in(x)$. At least one coordinate has nonzero $\ell$, and that coordinate is already principal for its corresponding $D_x$ or $D_y$.

The coefficient in $D_x(x)=xv$ has nonzero residue. Indeed, its tangent action is diagonal; symmetry in (2) makes the tangent action of $D_x$ zero on $y$. The socle character is therefore $(p-1)\epsilon(v)$, which is nonzero by (1). This completes the rank-two case without a correction argument.

### Rank one

Write

$$
\mathfrak t=\mathbb C H,
\qquad
H(x)=\lambda x,\quad H(y)=\mu y.
$$

If $\mathfrak u=0$, write $S_x=aH$ and $S_y=cH$. Symmetry gives $a\mu=c\lambda=0$. Since $\ell\ne0$, after possibly interchanging $x,y$ one has $a\ne0$, $\lambda\ne0$, and $\mu=0$. The vector $x$ is a detected eigenvector for $S_x$, with nonzero eigenvalue $\gamma=a\lambda$; the other eigenvalue is $\delta=0$.

Suppose instead that $\mathfrak u=\mathbb C N$. The case $\lambda=0$ is impossible. Indeed, a lifted semisimple derivation then has generator weights $(0,1)$ after scaling. With eigenvector generators, the defining ideal is homogeneous in $y$. Its coefficient ideal at each $y$-degree is a local ideal in $\mathbb C[x]$, hence a power of $x$. The quotient is therefore monomial, and the Gorenstein property again forces a rectangle. Every derivation of that rectangle preserves $(x)$, contradicting $N(x)=y$ on the tangent space.

We may therefore assume $\lambda\ne0$. Write

$$
S_x=aH+bN,
\qquad
S_y=cH+dN.
$$

Symmetry gives $c=0$ and $d=a\mu$. Moreover, $a\chi(H)\ne0$ because $\ell\ne0$ and $\chi(N)=0$.

For every integer $k\ge1$, the ratio

$$
\lambda=2k\mu
\tag{3}
$$

is impossible. To see this, lift the torus and rescale its weights to $(2k,1)$. Take the weight $1-2k$ component of a derivation whose tangent action is $N$. In torus eigenvector generators it is exactly

$$
\Delta(x)=y,\qquad \Delta(y)=0.
$$

There are no other monomials of the required weights, and derivations kill the possible constant term when $k=1$. The grading is positive. Let $\lambda_B$ be a Frobenius functional supported on its top degree. Since $\Delta$ has negative degree, $\lambda_B\Delta=0$. Hence, for every monomial $x^iy^j$,

$$
\lambda_B(yx^iy^j)
=\frac{1}{i+1}\lambda_B\Delta(x^{i+1}y^j)=0.
$$

Nondegeneracy implies $y=0$ in $B$, a contradiction.

In particular $\lambda\ne2\mu$. Set

$$
t=-\frac{b}{a(2\mu-\lambda)},
\qquad z=x+ty.
$$

Then

$$
S_z(z)=\gamma z,
\qquad
\gamma=a\lambda\ne0,
\qquad
\ell(z)=\ell(x)\ne0.
$$

The other eigenvalue of $S_z$ is $\delta=a\mu$, and (3) shows

$$
\gamma\ne2k\delta\qquad(k\ge1).
\tag{4}
$$

This conclusion also holds in the preceding diagonal rank-one case, where $\delta=0$.

## Correction in the local algebra

The following elementary correction applies to the rank-one cases. It does not require $\operatorname{gr}_{\mathfrak m}B$ to be Gorenstein.

Choose a lift $a\in\mathfrak m$ of the detected tangent eigenvector $z$, and start with $v=\gamma$. Suppose inductively that

$$
e=\Pi(a,a)-av\in\mathfrak m^k,
\qquad k\ge2,
\qquad \epsilon(v)=\gamma.
$$

Replacing $a$ by $a+b$, $b\in\mathfrak m^k$, and $v$ by $v+c$, $c\in\mathfrak m^{k-1}$, changes the error modulo $\mathfrak m^{k+1}$ by

$$
(2D_a-\gamma)b-ac.
\tag{5}
$$

All omitted terms lie in $\mathfrak m^{k+1}$ by the biderivation filtration estimate.

The quotient

$$
A_k/(zA_{k-1})
$$

has dimension at most one, generated by the $k$th power of the other tangent coordinate. The derivation induced by $D_a$ acts on this quotient by $k\delta$. This remains true if its tangent matrix has a Jordan block, because it preserves the line $\mathbb Cz$ and acts on $W/\mathbb Cz$ by $\delta$.

By (4), the first term in (5) is invertible on that quotient. Choose $b$ to cancel the error there, then choose $c$ to cancel the remaining element of $zA_{k-1}$. The new error belongs to $\mathfrak m^{k+1}$.

The finite induction terminates because $\mathfrak m$ is nilpotent. It produces

$$
\Pi(a,a)=av,
\qquad
\epsilon(v)=\gamma\ne0.
$$

All corrections to $a$ lie in $\mathfrak m^2$, so $\epsilon F(a)=\ell(z)\ne0$ is retained. Both $F(a)$ and $v$ are units, proving the statement.

## Scope

This is a structural result for all local Frobenius algebras of embedding dimension at most two admitting a tangent unit detector of differential order at most two. It is not a claim about arbitrary embedding dimension. The proof uses the classification of algebraic solvable Lie subalgebras of $\mathfrak{gl}_2$ and the fact that the quotient of the associated graded algebra by one tangent direction is generated by a single remaining direction.

In the VOA setting, the low-weight Zhu-generation hypothesis supplies such a detector when $B\ne\mathbb C$. Combining this note with principal-direction normalization therefore removes the separate free-direction and actual-torus assumptions in embedding dimension two. The later maximal-torus theorem removes the embedding-dimension restriction for the VOA application. An extension of this standalone finite-algebra theorem to arbitrary embedding dimension is not proved here; the remaining VOA gap concerns the existence of a detector of weight at most two.
