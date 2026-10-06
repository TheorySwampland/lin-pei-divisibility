# Review of the balanced shell criterion

Lacia independently reviewed the new derivation in [the root message](root-balanced-shell-2026-10-06.md), using the frozen Lagrange identity and balanced theorem as already verified inputs. No previous certificate was rerun. The new argument and both small-parameter filters pass.

The quotient $O=(\Theta_L-\Theta_F)/9$ is integral because all vectors outside $F$ have orbit length nine. Inside $F$, moving orbits contribute a factor three to multiplicity and another factor three after differentiation because $F=B(3)$; fixed vectors have norm index divisible by nine. This proves the stated integrality and support of $D\Theta_F/9$.

In the exact Lagrange identity, dividing the correction by nine produces $-80n\Theta_L S/E_4$, since $DE_4=240S$. Thus the numerical factor in (5) is correct. The reductions $S\equiv\Delta$, $\Theta_L\equiv\Theta_J(q^9)$, and $\varphi^{-24n}\equiv\varphi(q^3)^{-8n}$ give exactly the stated series $C$.

For $n\equiv1\pmod3$, the extra Frobenius step restricts the correction to $n\equiv1\pmod9$. If $n=9z+1$, positivity of $c=9z+1-3a$ gives $a\le3z$, and $a\equiv c\equiv n\equiv1\pmod3$ improves this to $a<3z$. Therefore every term in the reduced expansion of $\Theta_J\Delta^{-z}$ is a nonzero power $\Delta^{i-z}$ with $i<z$, whose constant coefficient vanishes modulo three. This also makes clear that $z=0$ admits no parameters and creates no missing endpoint.

After the correction vanishes, every contributing index is $m=n-3j\equiv n\pmod3$, so the factor $m/n$ reduces to one. Also $m>0$ is prime to three, whence $[q^m]O=N_m/9$. This proves (1) exactly as stated. For the displayed examples, $p_{32}(1)=32\equiv2$; $p_{56}(1)=56\equiv2$ and $p_{56}(2)=56+\binom{57}{2}=1652\equiv2$.

The conclusion remains a finite criterion for actual lattices, not a cancellation theorem. The distinction is accurate and should be retained when the derivation is saved in `work/`.
