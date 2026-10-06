# Forward String section review

Lacia reviewed the final [forward String-section construction](clifford-forward-string-section-2026-10-06.md), including the corrected module convention, canonical central functor, generator calculation, and formulas (4)–(12). A separate [independent finite review](walsh-review-forward-string-2026-10-06.md) confirms the corrected convention and the whole-category skeletal central lift.

**Verdict: PASS for the stated finite categorical correspondence and its provenance.** A coherent section gives actual global code-module rows by \(B=A+a\otimes a\), and one global discrete-torsion change can make that section singular. The corrected central functor has the actual free-module functor as its forgetful composite, so the argument retains the section's multiplication. The construction remains relative to the chosen actual reference section and does not identify its rows with a spectral or cubical Euler phase.

## Module convention and actual functor

The initial formulation allowed either parity de-equivariantization and relied on metric classification to produce an equivalence. Those facts alone would not identify its forgetful tensor functor with the actual free-module functor. The final formulation resolves this point.

Let \(c\) be the original braiding on \(\mathcal B=\mathcal C\boxtimes\mathrm{sVec}\). The category \(\mathcal E^-\) uses the left action
\[
A\otimes M\xrightarrow{c_{M,A}^{-1}}M\otimes A\xrightarrow{r}M
\]
associated with a right action \(r\). This agrees with the reverse-braiding module convention in the local-net bridge, because \(c^{\mathrm{rev}}_{A,M}=c_{M,A}^{-1}\).

This is precisely the convention preceding [EGNO, Proposition 8.8.10, equations (8.24)–(8.27)](https://math.mit.edu/~etingof/egnobookfinal.pdf). That proposition gives the canonical central lift of the free functor, with its forgetful composite equal to the free functor as a tensor functor. Applied here, it supplies
\[
\Phi:\mathcal B\longrightarrow Z(\mathcal E^-),
\qquad U\Phi\cong F.
\]
The source is the actual original code category with its external fermion. For the other right-to-left action convention, the corresponding central source would be reverse braided; overlooking that distinction would lose the claimed provenance. No such switch remains in the final note.

## Reference gauge and central label

Put \(\mathcal S=\mathcal C_{L_0}\boxtimes\mathrm{sVec}\). The free restriction \(F|_{\mathcal S}\) is the actual tensor equivalence used as reference. The multiplication on \(L_0\) is commutative as well as associative, so its braiding becomes trivial in that multiplication gauge. The external fermion retains its self-braiding \(-1\). Consequently the half-braiding of its descended central object is exactly
\[
\eta(\gamma,e)=(-1)^e.
\]
This conclusion uses the central structure and tensor gauge, not merely the identity of the underlying parity object.

Because \(F|_{\mathcal S}\) is essentially surjective, computing the half-braiding on its objects computes it on all of \(\mathcal E^-\). Braidedness of \(\Phi\) therefore gives
\[
\Phi(\ell_\beta)=(\beta,0;0,0),
\qquad
\Phi(f)=(0,1;0,1).
\]
For a diagonal charge \(j_\lambda\), the underlying object \(F(j_\lambda)\) is the unit. Its half-braiding with a reference flux equals its monodromy with that flux, since the latter's half-braiding with the unit is trivial. The known code monodromy is \((-1)^{\lambda(\beta)}\), and the monodromy with the external fermion is one. Hence
\[
\Phi(j_\lambda)=(0,0;\lambda,0).
\]
These generator values are sufficient because the simple group is \(J\oplus\operatorname{Irr}(\mathcal S)\). Decomposing
\[
(k_\lambda+\ell_\beta)\boxtimes f^d
=j_\lambda+\bigl(\ell_\beta\boxtimes f^{d+\lambda(t)}\bigr)
\]
proves formula (4) with its actual tensor functor.

A finite model independently checks the convention. In coordinates \((\lambda;\beta,e)\) for \(J\oplus\operatorname{Irr}(\mathcal S)\), choose trivial associator and braiding
\[
c\bigl((\lambda;\beta,e),(\mu;\gamma,f)\bigr)
=(-1)^{\lambda(\gamma)+ef}.
\]
Its quadratic form is exactly the actual one. The regular-algebra gauge on \(J\) and the actual commutative multiplication gauge on \(\mathcal S\) can be fixed simultaneously, since their intersection is the unit. With the corrected inverse-braiding module convention, the free functor is the quotient to \((\beta,e)\) in this model. Its central half-braiding is \((-1)^{\lambda(\gamma)+ef}\), giving exactly the three generator values above.

The image centralizes \((0,1;0,1)\). Explicitly, the centralizer condition is \(\xi=e\), so every relative-center simple has a unique preimage under (4). The images are invertible simples, scalar endomorphisms are preserved, and distinct labels stay distinct. Thus \(\Phi\) is fully faithful and essentially surjective onto this relative center. The twist check in the note agrees with this stronger functorial proof.

## Coherent section and center transport

In the reference tensor gauge, a coherent section has object labels \((\beta,a(\beta))\). Compatibility with tensor product forces \(a\) to be linear. Its normalized products form a two-cocycle \(b\), whose commutator is an alternating bicharacter. Since \(D\) has exponent two, write that commutator uniquely as \((-1)^{A(\beta,\gamma)}\) with \(A\) alternating bilinear. The usual \(U(1)\)-cohomology classification identifies \([b]\) with this commutator; no extra symmetric torsion class is missed.

The shear functor \(T_\sigma(\beta,e)=(\beta,e+a(\beta))\), with tensorator \(b(\beta,\gamma)\), pulls the central fermion back to the character \((-1)^{a(\gamma)+e}\). Thus the new relative-center condition is
\[
\xi=e+a(\beta).
\]
The proposed flux objects \((\beta,0;0,a(\beta))\) satisfy that condition and have trivial twist. Their half-braiding with one another is also trivial, so their canonical group multiplication is bosonic and commutative.

For a half-braiding, a tensor functor with tensorator \(b\) contributes the ratio \(b(\beta,\gamma)/b(\gamma,\beta)\). Substituting
\[
T_\sigma^{-1}(\gamma,e)=(\gamma,e+a(\gamma))
\]
therefore gives exactly
\[
\chi(\gamma,e)=(-1)^{A(\beta,\gamma)+a(\beta)a(\gamma)+a(\beta)e}.
\]
In particular, the sign of the tensorator commutator and the extra \(a\otimes a\) term are correct.

## Actual row and global normalization

Inverting the canonical label formula yields
\[
\lambda_\beta(u)=B(\beta,u)
=A(\beta,u)+a(\beta)a(u).
\]
The projected code label is \(k_{\lambda_\beta}+\ell_\beta\). Its dependence on \(\beta\) is linear, so it is an actual fusion section. Symmetry of \(B\) gives the required global polarization law. No evaluation of an Euler factor, and hence no nonvanishing assumption, enters this construction.

The external parity coordinate in the preimage is
\[
d_\beta
=a(\beta)+\lambda_\beta(t)
=A(t,\beta)+(1+a(t))a(\beta)
=\epsilon(\beta).
\]
Since the full preimage is bosonic, its projected code twist is precisely \((-1)^{\epsilon(\beta)}\). This also follows by evaluating \(B(\beta,t+\beta)\). The function \(\epsilon\) is linear and
\[
\epsilon(t)=(1+a(t))a(t)=0.
\]

There is an explicit global torsion correction. Choose \(u\in D^*\) with \(u(t)=1\), and put
\[
A_0(x,y)=u(x)\epsilon(y)+\epsilon(x)u(y).
\]
It is alternating bilinear and satisfies \(A_0(t,y)=\epsilon(y)\). A normalized two-cocycle representing \(A_0\) changes the section products globally and makes the new twist defect zero. All resulting external parity coordinates vanish, so the transported commutative algebra is contained in \(\mathcal C\boxtimes1\). Its support is the resulting actual singular complement. This is the point at which the usual holomorphic framed-extension reconstruction applies.

The correction is a change of the String torsor class; it is not an assertion that every initially supplied trivialization was already bosonically normalized. Once applied, the actual free functor recovers the normalized coherent section, because \(U\Phi\cong F\) is built into the construction.

Finally, every symmetric relative form determines
\[
a(\beta)=B(\beta,\beta),
\qquad A=B+a\otimes a.
\]
The diagonal of a symmetric bilinear form over \(\mathbb F_2\) is linear. The resulting \(A\) has zero diagonal, and hence is alternating. These formulas invert \(B=A+a\otimes a\) uniquely. Singularity becomes exactly
\[
A(t,-)=(1+a(t))a,
\]
as claimed. Thus the correspondence and its global normalization are proved by explicit maps and multiplication coherence.

## Scope

The corrected proof provides global module rows, their relative Spin and String parameters, and an actual global bosonic normalization. It includes the central and forgetful compatibility needed to trace the construction back to the supplied coherent section. Equality with a separately specified cubical trivialization, a geometric transgression, or a spectral Euler section remains a distinct statement. The proof does not infer any such equality from the local rank-four laws.
