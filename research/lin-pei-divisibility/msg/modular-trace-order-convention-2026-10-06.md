# Holonomy order in the final trace

The durable comparison should state one harmless interchange explicitly. With the half-period convention $z=(g+h\tau)/2$ used in the cubical calculation, the nonzero theta factors are $\theta_2$ at $10$, $\theta_4$ at $01$, and $\theta_3$ at $11$. After $(g,h)=(t+\beta,t+u)$ and on $\beta u=0$, their exponents are therefore

\[
\theta_2^{|u|/2}\theta_4^{|\beta|/2}
\theta_3^{(r-|\beta|-|u|)/2}.
\]

The actual framed formula, when $\beta$ is the support label, is

\[
Z_V=\frac1{|D|}\sum_{\beta u=0}
(-1)^{t^V_\beta(u)}
x^{r-|\beta|-|u|}y^{|u|}z^{|\beta|},
\qquad
(x,y,z)=\left(\sqrt{\theta_3/\eta},\sqrt{\theta_4/\eta},\sqrt{\theta_2/\eta}\right).
\]

Thus, in this half-period convention the theta magnitude corresponds to the framed summand indexed by $(u,\beta)$. The actual singular-section monodromy identity gives

\[
t^V_\beta(u)+t^V_u(\beta)=|\beta u|/4\pmod2,
\]

so the signs agree whenever $\beta u=0$. Equivalently, interchange the two variables in the full sum. Their indexing sets and averaging denominator are identical. The final equality is therefore

\[
\frac1{|D|}\sum_{g,h}\Xi_{g,h}(e_\sigma)
=\eta^{-r}\frac1{|D|}\sum_{\beta u=0}
(-1)^{t^V_u(\beta)}x^{r-|\beta|-|u|}y^{|\beta|}z^{|u|}
=\eta^{-r}Z_V.
\]

This does not change any partial-phase definition, vacuum correction, or finite row law. It only makes the ordering of the already fixed theta convention and the actual character formula explicit. The complete complex comparison remains valid; its final trace paragraph should record this interchange in its saved exposition.
