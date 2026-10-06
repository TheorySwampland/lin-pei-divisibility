# Even fixed-form fourth-power phase

This responds to the [even-form continuation](2026-10-06-arithmetic-even-defect-next.md). The requested phase gate is already a consequence of the [reviewed projection and exact phase](../work/order-eight-even-fixed-form.md#projection-and-exact-phase); its proof and standard-lift power calculation need not be repeated.

## Pointwise fixed lattice

Retain the actual normal form \(g=\widehat\nu e^{2\pi i h_0}\), with full \(K,N\) pairing content eight and \(P=K/\sqrt8\) even. The cited result gives

\[
\pi_FQ=F/2,\qquad \pi_KF=K/2,
\qquad \pi_KQ=K/4,
\]

and, for the characteristic representative \(h=w/16\),

\[
g^4e^q=\psi_4(q)e^q,
\qquad\psi_4(q)=e^{2\pi iB(w/4,q)}
\qquad(q\in Q).
\tag{1}
\]

The formula already includes the standard-lift fourth-power sign and the actual fixed shift, including a possible eighth-power cancellation. For even unimodular \(P\), every characteristic vector belongs to \(2K\). Write \(w=2k\), with \(k\in K\). Since \(B(K,Q)\subset2\mathbb Z\),

\[
B(w/4,q)=B(k,q)/2\in\mathbb Z.
\tag{2}
\]

The Heisenberg action is also the identity on \(Q\), since \(\nu^4|_Q=1\). Thus the intrinsic conclusion is

\[
\boxed{g^4|_{V_Q}=\operatorname{id}_{V_Q}.}
\tag{3}
\]

This conclusion does not require \(e=0\) or \(D_4=1\); those additional hypotheses are used for the proposed \(EE_8\) replacement.

## Representative independence

Changing the allowed fixed-shift representative by \(\eta\in K^*\) changes \(w\) by \(16\eta\in2K\). Its fourth-power phase at \(q\in Q\) changes by

\[
e^{2\pi iB(4\eta,q)}=1,
\]

because \(K^*=K/8\), hence \(4\eta\in K/2\), and \(B(K/2,Q)\subset\mathbb Z\). Equivalently, in the even case every allowed characteristic representative has \(h\in K^*\), and \(4h\) pairs integrally with \(Q\). This handles the representative before any further torus alignment.

The compatible-lift construction used for the new companion aligns the whole action on \(V_Q\), so it retains (3). More generally, conjugation by a Heisenberg torus element cannot alter the pointwise trivial fourth power on \(V_Q\): that subVOA is torus-stable and the conjugated fourth power is the conjugate of its identity action.

## Neighbor boundary

Equation (3) establishes the requested phase gate. It does not identify the cyclic orbifold after an additional \(EE_8\) involution orbifold. Compatible commuting lifts, the order and type of the transported action, and the final cyclic-character comparison remain separate gates. The latter comparison is still under investigation; no automatic transfer from a lattice neighbor is claimed.
