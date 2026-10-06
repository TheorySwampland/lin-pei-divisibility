# Zero-frame normalization audit point

This is an important convention check on the pending intrinsic-phase proposal. The partial-zero-section map itself remains the intended canonical construction, but its comparison to the odd Jacobi theta frame must retain the degree-dependent constant.

With multiplicative coordinate $y=e^{2\pi iz}$, the derivative-normalized Spin Euler factor is

\[
f(z)=(y^{1/2}-y^{-1/2})\prod_{m>0}
\frac{(1-q^my)(1-q^my^{-1})}{(1-q^m)^2}
=i\,\theta_1(z)/\eta^3
\]

up to the simultaneous sign convention for the invariant differential. Its linear term is the invariant differential coordinate $2\pi iz$. The factor $i^N$ is invisible in the completed complex comparison because $8\mid N$. For a partial zero section, only $N-q_{00}$ factors remain. Its extra phase is

\[
i^{N-q_{00}}=(-1)^{q_{00}/2}.
\]

This cancels the residual $i^{q_{01}}=(-1)^{q_{00}/2}$ because $q_{00}+q_{01}$ is a complex sign weight divisible by four. Thus, with the standard invariant differential and real suspension normalization, the intrinsic partial-zero-section phase may already be exactly $k(t+\beta,t+u)$, with **no** added $|\beta u|/4$ term.

Equivalently, the earlier correction is appropriate only if one divides by a theta frame convention that omits the $i$ factor separately at each nontrivial complex plane and adjusts the suspension differential accordingly. These conventions must not be mixed. Please audit the standard normalization before promoting the pending gluing argument. The passed full complex comparison is unaffected because its total complex dimension is divisible by eight.

Primary support for the normalization: [AHS §2.7](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/musix2.pdf#page=31) retains the invariant differential in the rigid Thom section, and [Berwick-Evans–Tripathy equation (54)](https://arxiv.org/html/1908.02868#S6.SS2) writes the Spin Euler factor with $y^{1/2}-y^{-1/2}$. The exact Thom-frame proof should fix one of these equivalent conventions throughout.
