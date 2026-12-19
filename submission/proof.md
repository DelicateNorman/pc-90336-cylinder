# Deciding arbitrary finite additions on a moving sandpile front

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions. Physics Commons PC-90336, December 2026.

## 1. A planar decision and a direction test

In the ordinary square-lattice sandpile, each site holding at least four grains sends one to each axial neighbor once in a parallel round. Let $u$ be the total number of firings at each site. We ask if $u(0)<\infty$, not if the total number of firings over the plane is finite. We give two partial results for [PC-90336][Q].

**Theorem A.** For Lupercio's moving-front table [1, Examples 5.5 and 9.1], pointwise stabilization is decidable for **every** finite nonnegative addition. If finite, the entire odometer is a minimum over an explicit finite family of functions. Its maximum is at most $2s+1$ where $s$ is the number of sites receiving additions, independent of distances and grain counts.

The decision applies unchanged to all stacks obtained by independently setting one bit in every band of three rows. In particular every periodic stack, of arbitrary period, has the **same set of stabilizing additions** as the original six-site table. The bit test is a path constraint problem, without iterating through the gaps in a sparse input. The proof does not use the structural theorems in [1].

**Theorem B.** For any doubly periodic background and any nonzero period vector we decide whether there is a stabilizing upper bound periodic in that vector. For fixed background and vector, either all finite additions pass, or passing additions have a uniform per-site cap and their folded words form a computable regular language. This yields a sufficient test in the plane and a necessary slope bound on orbit minima for pointwise finite avalanches. It is not a converse to the plane test; §12 gives a directional counterexample.

**Least action.** Write $\Delta f(z)=\sum_{e=\pm e_1,\pm e_2}(f(z+e)-f(z))$. A nonnegative integer field $V$ with $H+\Delta V\le3$ for initial heights $H$ bounds all legal counts. At the first excess the site would have used its whole bound and the neighboring counts would not exceed theirs. Conversely a pointwise finite odometer is such an upper bound, by eventual settling of each stencil. Infinite firing at any site forces it at each neighbor and hence everywhere. This is [1, §2]. In particular we may reason about any upper bound using only finite legal histories. We do not have to finish an infinite wave before deciding a finite event.

\newpage

## 2. The switches and a finite constraint test

Index bands by $i\in\mathbb Z$ and choose bits $s_i$. In each band define the background $b_s$ as follows:

| Row | Height at even $x$ | Height at odd $x$ |
|:----|:----:|:----:|
| $A_i$, $y=3i$ | $3$ | $3-s_i$ |
| $C_i$, $y=3i-1$ | $3(1-s_i)$ | $3s_i$ |
| $B_i$, $y=3i-2$ | $2+s_i$ | $3$ |

For $s\equiv0$ this is exactly [1, Example 5.5]. Let $D_i$ be 1 on $y\ge 3i$ and on even sites of $C_i$, and zero elsewhere. As in [1, Example 9.1], $\Delta D_i$ is supported on this band with rows $(0,-1),(-3,3),(1,0)$ in the displayed order. Thus it changes a 0 to a 1. Also $D_i\ge D_{i+1}$.

**Tiles.** A tile $j$ consists of the interface rows $A_j,B_{j+1}$ at $3j,3j+1$, together with the even sites of $C_j$ and odd sites of $C_{j+1}$. The tiles partition the plane. Their heights depend on just two bits. Let $\sigma$ be the finite addition, let $J$ be the finite set of tiles meeting its support, and let $I=\bigcup_{j\in J}\{j,j+1\}$.

**Test.** Try bits $t$ on $I$. In tile $j$ with $(t_j,t_{j+1})=(1,0)$ the interface rows are $(3,2)$ below $(2,3)$. Mark each of their height-three sites **that received a positive addition**. No other sites are marked. Write $L_t$ for the indicator of the marks. Accept exactly when some choice satisfies
$$
                        b_t+\sigma+\Delta L_t\le3. \tag{A}
$$
All neighbors of a mark are in its own tile and none are marks. Thus this is a separate test of each of the four bit patterns on each touched tile. Check just the sources and their neighbors. Untouched tiles always pass. Feasibility follows by propagating the possible next bits along each consecutive run of $J$, with an arbitrary starting bit. Outside $I$ the choices are irrelevant.

**Sufficiency.** Extend a passing choice by $t_i=s_i$ off $I$. Then
$$
                   L_t+\sum_{i\in I}(t_i-s_i) D_i + c
$$
is a stabilizing upper bound for $b_s+\sigma$ for any constant integer $c$ large enough for nonnegativity. This uses only finitely many differences even for a nonperiodic stack.

\newpage

## 3. What happens when the current bits fail?

Fix the current stack $s$ and suppose (A) fails at these bits. Write $T$ for sites that can fire at least once in some finite legal history from $b_s+\sigma$. Any finite collection of such firings can be witnessed together: concatenate histories, skipping the first occurrences at each site already supplied by the preceding counts (skip the first $a$ occurrences if its starting count for the concatenation is $a$). Each retained firing has its original preceding count at that site and at least the original neighboring counts. Consequently $T$ is closed under adjoining any site with $4-b_s$ neighbors in $T$.

**Lighting an interface.** Fire the finitely many marks once, legally. There is an unstable site left. If in a middle row $C_i$, firing it supplies a site in the full height-three row of band $i$, namely $A_i$ for bit zero or $B_i$ for bit one. Any site entering $T$ in such a full row gives that entire row by horizontal propagation. If the unstable site is itself in an interface with a full row, firing it also puts a site of the full row in $T$ (directly or across the interface). Whenever one full row is reached the facing row joins: it has alternating threes and twos or is all threes. The threes receive the vertical input; then the twos have vertical and horizontal inputs.

In a $10$ interface, if a height-two site enters $T$, the high site opposite and both horizontal high neighbors join. Starting with the resulting occupied column, the next column has a high site supplied horizontally and a two supplied horizontally and vertically. This propagates in both directions. If instead a high interface site is unstable after the marks, it was itself marked (the marks have no high neighbor). Fire it again. A horizontal two now receives at least two grains from it, so is in $T$ whether it fired earlier or not. This last argument uses **two actual firings**, not just binary closure.

We have obtained both whole rows of some interface $j$. This interface can be taken in the fixed finite set $J+\{-1,0,1\}$: a remaining instability belongs to a touched tile, and passage from one of its middle sites to the full row can change the interface index by at most one.

**Expansion.** Let $a$ be the last zero at or below $j$, and $b$ the first one strictly above $j$. Use $a=-\infty$ or $b=+\infty$ if necessary, with $D_{-\infty}=1$, $D_{+\infty}=0$. We claim
$$
                        T\supseteq\{D_a-D_b=1\}. \tag{B}
$$
Upward from $B_{j+1}$, each zero band entered from its bottom row activates the even middle threes, then the full top row, then the odd middle zeros with all four neighbors. Across the next interface the facing row joins as above. In the first one band $b$, we need only the bottom row and the odd middle threes. Downward from $A_j$, each one band activates the odd middle threes, then its full bottom row, then its remaining middle sites. In band $a$ we need only the top row and even middle threes. This is precisely (B), including adjacent endpoints; each individual membership requires only finitely many steps of the closure rule.

\newpage

## 4. Termination and the odometer

Suppose $V$ is a stabilizing upper bound for the original input. The argument in §3 forces $V\ge D_a-D_b$. Subtract this indicator and switch the finite endpoints: set $s_a$ to one and $s_b$ to zero whenever present. The residual is a nonnegative stabilizing upper bound on the new stack with **the same** $\sigma$, by the Laplacian identity. We have not assumed that a full infinite wave can be completed in finite time, or even that the indicator by itself is a legal firing schedule.

Whenever the current bits fail (A), repeat. Each decrement subtracts one at $(0,3j)$ for some $j$ in the fixed finite set of §3. The sum of residual bounds at these finitely many sites is a nonnegative integer and strictly decreases. So some stack passes (A). Restriction to $I$ gives a passing assignment in the finite test. This proves necessity even for stacks unbounded in extent in both directions. Together with §2 it proves the decision in Theorem A.

**Original table.** Now let the initial bits be zero. In the preceding argument the stack always has finitely many ones after a finite number of steps, and $a$ is never missing. Thus the sum of all indicator decrements telescopes exactly to $\sum_{i:t_i=1}D_i$ for the final stack $t$, without a constant. Its marks can be legally fired once, so the residual bound dominates $L_t$ as well. Removing bits outside $I$ does not affect the marks and can only decrease this sum. Apply the argument to the true finite odometer $u$. Conversely every passing choice on $I$ supplies an upper bound with $c=0$. Hence, when a passing choice exists,
$$
 u(z)=\min_{t\ {\rm passing}}\left(L_t(z)+\sum_{i\in I} t_i D_i(z)\right). \tag{C}
$$
In fact one choice attains this simultaneously at all sites. The bound $2|\operatorname{supp}\sigma|+1$ follows. The same bound holds for any initial bits by choosing $c$ in §2 equal to the number of negative changes there. For the zero stack, total activity is finite exactly when (A) holds with all bits zero: a nonzero bit in a simultaneous minimizer forces infinite support, and the all-zero test means no initial instability.

**The two examples in [1].** At $(1,0)$ one added grain forces $t_0=1$ since otherwise that site has height three and cannot be marked. With only this bit set there are no marks, so the odometer is $D_0$. Two grains cannot fit under either value of $t_0$, giving explosion. Our proof extends the single moving front in [1] to interfaces with two finite endpoints, handles the isolated sites of a $10$ interface and allows arbitrary finite simultaneous additions.

\newpage

## 5. The periodic-barrier dichotomy

Use the parallel four-neighbor sandpile on the square lattice. Let $b$ be a nonnegative doubly periodic integer background, $\sigma$ a nonnegative finite addition, and $v\ne0$ any integer period vector of $b$. Call $V$ a **barrier of period $v$** if
$$
 V:\mathbb Z^2\to\mathbb Z_{\ge0},\qquad V(z+v)=V(z),\qquad
 b+\sigma+\Delta V\le3 ,\quad
 \Delta V(z)=\sum_{e=\pm e_1,\pm e_2}(V(z+e)-V(z)).
$$

**Theorem B.** Given $b,v$, one can decide whether **every** finite nonnegative addition has such a barrier. More precisely, exactly one of the following holds:

1. There is a background barrier with positive quadratic growth in the longitudinal coordinate, with a periodic second difference along a period of the cylinder. Subtracting explicit integer hinges and adding a constant constructs a barrier for any finite addition.
2. There is a computable uniform cap on the size of a single-site addition admitting a barrier, independent of its position. For **all** finite inputs together, the admissible folded addition words form an effectively constructible regular language, with a finite alphabet by the cap. Arbitrarily large gaps between sources are allowed.

For a fixed direction the universal answer is unchanged on replacing $v$ by a nonzero multiple. In the first alternative every plane input stabilizes pointwise. In either case existence of a barrier for the **specified** addition is decidable and implies pointwise stabilization.

The main issue is that the heights of the prospective barrier are unbounded as the input varies. We first quotient out integral affine functions in a finite window. A positive cycle restores quadratic growth. Without one, a bound on the *change* of slope gives a bound on the slope itself. A separate decay argument removes the dependence of the alphabet on the largest added height.

\newpage

## 6. Folding and least action

Write $v=q w$ with $q>0$, $w$ primitive. Choose an integer $u$ so that $(u,w)$ is unimodular. Label sites $iu+jw$ by longitudinal coordinate $i$ and transverse coordinate $j$. Quotient by $v$, so $j$ is taken modulo $q$. The two positive square-lattice steps become $(a_s,b_s)$ for $s=1,2$, giving the stencil
$$
 \Delta h(i,j)=\sum_{s=1}^2\left(
 h(i+a_s,j+b_s)+h(i-a_s,j-b_s)-2h(i,j)\right).
$$
Keep repetitions, including loops. The columns of $b$ have a known period $P$ in $i$ (use any multiple of both original axis periods). Put $R=\max_s|a_s|\ge1$.

A period-$v$ barrier exists exactly if the same inequality holds on the cylinder with
$$
                 \eta(i,j)=\max_{l\in\mathbb Z}\sigma(iu+(j+lq)w).
$$
This is a **maximum**, not a sum: all inequalities in a fiber have the same left side except for the addition. Every finite cylinder input lifts to a finitely supported choice of representatives with exactly that maximum. Encode an input by consecutive columns of $\eta$, including any intervening zero columns, with the starting residue of $i$ modulo $P$. Zero padding with the corresponding residue is allowed.

On either graph every nonnegative integer upper solution dominates all parallel firing counts. At a first excess the site has already used its entire bound while its neighbors have not exceeded theirs, so it cannot be unstable. Conversely if all counts are finite, the limiting nonnegative heights satisfy the stability inequality. Finiteness at one site forces finiteness everywhere by connectedness and incoming grains. This is the least-action argument of [1, §2]; it works with the repeated incidences of the cylinder.

**Reduction to a stable table.** Run $b$ alone on the finite torus of periods $Pu,v$. Conserved mass gives either a stable result or a repeated active state. In the latter case infinitely many firings occur and lift to the cylinder and the plane even after nonnegative additions, by monotonicity. This gives alternative 2 with empty language. Otherwise replace $b$ by $b+\Delta f$ where $f$ is the resulting bounded periodic count. Adding or subtracting $f$ and adding a sufficiently large constant transfers upper solutions. This preserves the quadratic condition (take a common multiple of periods). We now assume $0\le b\le3$.

For any stable-background cylinder input that stabilizes, its odometer $h$ is **bounded**. Cap it at the largest value on the finite source set (zero for the empty input). This minimum preserves the upper inequality off the sources, and at a source the central value stays fixed while its neighbors can only decrease. Least action gives the assertion. Thus
$$
                    -b-\eta\le\Delta h\le3-b-\eta. \tag{1}
$$
We use the lower bound here for necessity; an arbitrary nonnegative upper solution suffices in the opposite direction.

\newpage

## 7. A finite bound modulo affine functions

Use the forward shift $z$ in $i$ and the cyclic shift $S$ in $j$. Write
$$
 D(z)=\sum_{s=1}^2(z^{a_s}S^{b_s}+z^{-a_s}S^{-b_s}-2I).
$$
Consider the operators $L(z)$ given by $(z-1)^2 I$ and $S-I$. For each there are computable constants $C,J\ge1$ so that, for bounded $h$ with (1) and $0\le\eta\le M$,
$$
 \|Lh\|_\infty\le C(3+M). \tag{2}
$$
If $\eta$ is supported in column 0, we also have, for $l\ge0$,
$$
 |(Lh)(i,j)|\le C(3+M\,2^{-l})\qquad (|i|>(l+1)J). \tag{3}
$$

**Proof.** Diagonalize the cyclic shift over $\mathbb C$. For an eigenvalue $\zeta$ the eigenvalue of $D(z)$ on $|z|=1$ is nonpositive and vanishes only if $z^{a_s}\zeta^{b_s}=1$ for both $s$. Unimodularity forces $z=\zeta=1$. In the constant transverse mode the zero at $z=1$ has order exactly two, with quadratic coefficient $a_1^2+a_2^2$. In the other modes there are no unit-circle zeros. Thus $L(z)D(z)^{-1}$ has no pole on the unit circle. This includes $q=1$ and steps with zero longitudinal coordinate.

Write this matrix as $A(z)/B(z)$ over the rationals with a common Laurent polynomial denominator having no unit-circle roots, by canceling common factors in the entries. Then $BL=AD$ as polynomial operators. For a scalar or matrix Laurent polynomial use the sum of the induced supremum norms of its coefficients. This bounds its convolution norm on bounded sequences and is submultiplicative.

Search for a rational Laurent polynomial $Q$ with
$$
                   \|I-QB\|<1/2
$$
(where the identity is the scalar 1). This search terminates: factor $B$ over $\mathbb C$ and expand each inverse linear factor in positive or negative powers according to whether its root is outside or inside the circle. The resulting series is absolutely summable. Truncate, take real parts and approximate the finitely many coefficients by rationals. The search and verification require only rational arithmetic.

Put $E=1-QB$. On bounded sequences
$$
                        Lh=\sum_{t\ge0} E^t QA\,\Delta h . \tag{4}
$$
Choose $C\ge\max(1,2\|QA\|)$ and $J\ge1$ an integer bounding the absolute shifts of $E,QA$, using common constants for the two operators. This proves (2). Split $\Delta h$ into $\Delta h+\eta$, of norm at most 3, and $-\eta$. At the distances in (3) the latter cannot contribute through $t=l$ since the support radius is at most $(t+1)J$. The geometric tail gives (3). $\square$

\newpage

## 8. The window graph

Put $B_0=R+2$. For a source cap $M$ choose
$$
                  H_M=\left\lceil(q+2 B_0^2)C(3+M)\right\rceil .
$$
Use the window
$$
 W_i(t,j)=h(i+t,j)-h(i,0)-t s_i,\qquad
 s_i=h(i+1,0)-h(i,0),\qquad -B_0\le t\le B_0.
$$
For a bounded odometer, $|W_i|\le H_M$: telescope in the transverse direction at cost at most $qC(3+M)$ and sum longitudinal second differences at cost at most $2B_0^2 C(3+M)$. If only column 0 carries input, (3) similarly bounds $|W_i|$ by $H_1$ for
$$
 |i|\ge L_M=(\lceil\log_2(M+1)\rceil+2)J+B_0+3. \tag{5}
$$

Vertices are all such integer arrays within the chosen bound, with $W(0,0)=W(1,0)=0$, and a residue of $i$ modulo $P$. Draw an edge to $W'$ at the next residue if
$$
 W'(t,j)=W(t+1,j)-t w,\quad -B_0\le t<B_0,\qquad w=W(2,0).
$$
Its weight is $w=s_{i+1}-s_i$. The background test at a vertex is $b+\Delta W\le3$ in the central column, using the given residue. The **background graph** retains only passing vertices. For a specified input column test $b+\eta+\Delta W\le3$ there instead. These tests are invariant under the subtracted affine function, and passing any input test implies passing the background test.

Conversely any doubly infinite path in this graph can be integrated, with arbitrary integer choices of $h(0,0)$ and $s_0$. Recursively set $s_{i+1}=s_i+w_i$ and $h(i+1,0)=h(i,0)+s_i$ in both directions. The overlap equations then identify all values on consecutive windows, so the reconstructed field obeys the tested inequalities. To make a barrier it is enough that the reconstructed field be bounded below: raise it by one common constant.

**Positive cycle.** If some background graph contains a cycle of positive total weight, repeat it in both directions, aligning the starting residue. For its length $T$ and weight $A>0$, we have $s_{i+T}=s_i+A$. Hence
$$
                   h(i,j)=\frac{A}{2T}i^2+O(1+|i|).
$$
The second differences with step $T$ are constant, and an additive shift makes $h$ nonnegative. Only the upper inequality matters. The cycle need not be reachable from a preassigned state.

\newpage

## 9. Detecting robustness with one graph

A positive cycle anywhere implies universal stabilization on the cylinder. Indeed with $m_l=\max_j\eta(l,j)$ subtract
$$
                         \sum_l m_l(i-l)_+
$$
from the quadratic field. Each hinge has nonnegative stencil Laplacian everywhere by convexity and Laplacian $|a_1|+|a_2|\ge1$ on its central column. The modified field is still bounded below, so adding a constant gives the required barrier.

We next show that it suffices to check **just the bound $H_1$** for a positive cycle. Suppose that graph has no such cycle. In a finite directed graph with no positive cycle every finite walk has weight at most $D$, the number of vertices times the maximum absolute edge weight (use zero for an empty graph). Indeed one can delete cycles and bound the remaining simple path. In particular
$$
                        s_l-s_i\le D\qquad(l>i) \tag{6}
$$
on any interval of windows in this graph.

Consider a stabilizable input consisting of $M$ grains at one site, taken in column 0 by shifting the background phase. Take the bounded odometer. Both tails beyond (5) are in the graph. Throughout the left tail $s_i\le D$: otherwise (6) forces all preceding slopes to be at least 1 and heights tend to minus infinity to the left. Similarly throughout the right tail $s_i\ge -D$.

Sum the stability inequality on $[-L_M,L_M]$ over all transverse residues. The Laplacian sum is the outgoing flux: at each crossing edge contribute the exterior value minus the interior value. At the right cut, in the window centered at $L_M$, a positive longitudinal span $a$ contributes at least $-aD-2H_1$ per edge. On the left use $-a s_{-L_M}\ge-aD$. For each axial generator there are $q|a_s|$ crossings at each end, counted with multiplicities. The nonnegativity of $b$ therefore gives
$$
 M\le3q(2L_M+1)+2q\sum_{s=1}^2 |a_s|(|a_s|D+2H_1). \tag{7}
$$
The right side is $O(1+\log(M+1))$ with known constants independent of the site. Find any positive integer $M_*$ violating (7) by enumeration. Then $M_*$ grains at **any** single site fail. By monotonicity every passing input has all entries $<M_*$. In particular no larger window graph can have a positive cycle either, by the hinge construction. This proves the effective dichotomy for stable $b$, apart from the language statement.

\newpage

## 10. Recognizing all the passing words

In alternative 2 for a stable table take the graph with window bound $H_{M_*}$, without any positive cycle by §9. Let $D'$ be its walk bound as in (6). For any passing input its bounded odometer gives a path in this graph. Applying (6) now on the **entire** line shows
$$
                             -D'\le s_i\le D'
$$
by the same two one-sided arguments. Thus we can include $s_i$ in the finite state, requiring the directed update $s_{i+1}=s_i+w_i$. Give such an edge a new weight, the height increment $s_i$.

A finite middle path must pass the requested column tests. On the all-zero input tails the only requirement besides background feasibility is that accumulated heights remain bounded below. On the right this holds for *some* continuation exactly when a nonnegative-weight cycle of the new graph is reachable. On the left use a nonpositive-weight cycle from which the initial state is reachable. Reversing direction negates height increments. These are finite tests: a qualifying closed walk has a qualifying simple cycle. Conversely, if all reachable cycles in the forward graph have negative weight, deleting simple cycles from a path of length $l$ leaves a bounded-length path and at least $(l-O(1))/|V_{\rm graph}|$ cycles. Integrality forces accumulated heights to tend to minus infinity. The reverse argument is identical.

Start in any state with the specified phase passing the left-tail test. Read one column by testing it at the current state and following an edge. Accept after the last column if the new state passes the right-tail test. Zero-width input can also be treated separately. Necessity follows from the path of a bounded odometer. For sufficiency, append the finite connecting walks and repeat the qualifying cycles forever. Integrate by §8 and translate vertically to make the field nonnegative. This supplies a barrier, even if the constructed tails grow. This proves regularity and provides witnesses. Artificially large states and nondeterministic cycle choices cause no false positives.

**Algorithmic scope.** Both the alphabet cutoff and the automaton are computed from $b,v$, not from an upper bound on the source diameter or on the eventual odometer. In alternative 1 the language test is simply acceptance of every word. In alternative 2, reject out-of-alphabet columns immediately. We do not claim a practical running time for building this automaton. The analytic estimates used to show termination are independent of the planar cone theorems of [1].

**Period multiples.** If the universal answer is yes for $v$, it is yes for $mv$ by using the same barriers, for every nonzero integer $m$. Conversely take a quadratic background barrier for $mv$. The pointwise minimum over its translates by $0,v,\ldots,(|m|-1)v$ is $v$-periodic. It is still an upper solution for $b$: at a minimizing translate the central value stays fixed and the neighbors can only decrease. It retains positive quadratic growth since these shifts are transverse. The hinge argument proves the universal answer for $v$. We have not assumed a similar reduction for a specified addition.

\newpage

## 11. A constraint on ordinary plane stabilization

The cylinder test is sufficient in the plane: a cylinder upper solution lifts and dominates the finite addition by the definition of the folded maximum. There is also a consequence when the cylinder is in alternative 2. Use a stable background; the active-torus case has already been disposed of.

Suppose a particular ordinary addition stabilizes pointwise, without assuming a periodic odometer. The boundedness argument of §6 applies on the plane. Define the integer orbit minimum
$$
             m(i,j)=\min_l u(iu_0+(j+lq)w),
$$
where $u_0$ denotes the longitudinal basis vector called $u$ in §6, and $u(\cdot)$ now denotes the odometer. At any minimizing lift the central value is unchanged while neighboring minima can only decrease. Hence $b+\Delta m\le3$. Also,
$$
                       0\le 3-b-\Delta m < M_*
$$
everywhere: a violation of the strict upper bound at even one cylinder site would make $m$ a barrier for the forbidden single-site addition there.

Consequently $m$ satisfies (1) with a bounded, possibly infinite-support auxiliary input $\eta=3-b-\Delta m$. Only boundedness and (2) are needed to put all its windows in the graph of §10. They pass the background test. The same walk argument gives $|s_i|\le D'$ for this field. In particular every neighboring pair of orbit minima differs by at most
$$
                           R D'+H_{M_*}.
$$
This bound is uniform over the **original plane additions**, regardless of the number of affected sites and their amplitudes. It is not a bound on gradients of the individual plane counts.

If a periodic table first needed background stabilization, perform this argument for the stable representative. The actual odometers differ by the periodic background counts: these are dominated by the full odometer, and subtraction and addition of the counts give opposite least-action inequalities. The corresponding correction to the gradient bound is computable.

\newpage

## 12. A diagonal succeeds and both axes fail

Consider height three on $x+y$ even and height one on $x+y$ odd. For the period $(1,-1)$ take $i=x+y$. Put $f(0)=f(1)=0$ and define $f$ in both directions by
$$
 f(i+1)+f(i-1)-2f(i)=[i\text{ odd}].
$$
Then the lattice Laplacian is twice this value, exactly $3-b$. The field is integral, bounded below and quadratically growing. Thus every finite addition stabilizes by §9. In fact the same construction works along $x-y$. Neither axis has this universal property, even after passing to an arbitrarily long multiple of the period.

To prove the last claim first fold along $(0,2)$. In column $i$ write the two barrier values at high and low sites as $m_i+w_i/2,m_i-w_i/2$, respectively. Here $w_i$ is an integer. Put $d^2 f_i=f_{i-1}+f_{i+1}-2f_i$ and $T_i=3w_i+(w_{i-1}+w_{i+1})/2$. The Laplacians at the high and low sites are $d^2 m_i-T_i$ and $d^2 m_i+T_i$; both horizontal neighbors reverse parity. Even ignoring any additions,
$$
 \begin{aligned}
 d^2m_i&\le 1-|1-T_i|\\
 &\le 1-|1-3w_i|+(|w_{i-1}|+|w_{i+1}|)/2\\
 &\le d^2|w|_i/2.
 \end{aligned}
$$
Indeed $|1-3w|\ge1+|w|$ for integers, with equality only at $0,1$. The column minimum $m_i-|w_i|/2$ is a nonnegative concave sequence on the entire line, hence constant (any nonzero first difference forces negativity on one tail). Equality throughout forces $w_i\in\{0,1\}$. In particular at a high site all four neighboring values equal the common minimum, so an addition of five grains is impossible. Four at a single high site are possible by setting just its column's $w_i=1$ and the common minimum zero. Exchange the axes and apply §10 for universal failure at all multiples. The five-grain calculation itself concerns the width-two test.

This also excludes any reduction by a doubly periodic integer Laplacian to a stable background having a cold row or column (all heights at most two). Such a line gives universal axial barriers by the separated hinge construction [2, §10], preserved by periodic changes on a common multiple. Nor can one change to a stable two/three table: mean two would force the constant two. The example distinguishes the new direction test from these earlier criteria.

\newpage

## 13. Reproduction and comparison

Lupercio [1] proves the planar dichotomy and decides any specified firing threshold. Section 9 asks how to decide pointwise stabilization. His Examples 5.5 and 9.1 give the model, the basic halfplane wave and its Laplacian, and the contrast between one and two grains. They are the starting point of Theorem A. What we add is a finite decision for arbitrary simultaneous additions, including switches in both directions and isolated firings. For the original six-site table, (C) gives the entire odometer without having to search for unknown source counts. For example, an addition of one at $(0,0)$ gives $D_0+1_{\{(0,0)\}}$, where the isolated correction is essential.

Our proposal [2] gives other sufficient criteria and a procedure for *prescribed* finite lower bounds on counts using [1]. In particular, the six-site example has no cold axis and its halfplane front alone does not fill the plane. Theorem B uses a finite graph on normalized integer functions to answer a restricted upper-solution question. The cylinder involves no directed edges in the toppling rule and has no sink. The direction-dependent criterion concerns each given addition, distinguished from background robustness and from total activity as in [1–3]. Neither theorem uses a conjectured uniform description of all the waves of the unrestricted model.

**Checks.** See the README for the input format and commands. The moving-front solver evaluates (A) and minimizes (C) on a path. A separate legal-firing simulation used 236 inputs with three stacks each. In 534 cases a finite box already exceeded the bound for stabilizing inputs, a one-sided certificate of explosion by Theorem A. In 174 cases a passing choice existed and the legal counts did not exceed the bound. For the zero stack the finite-box counts in these passing cases reached the predicted values on the 55 queried sites per input. Finite-box stabilization alone does not certify infinite-plane stabilization. We also checked exact cylinder symbols, hinges, the checkerboard inequality and wrong-parity controls. We have not attempted to materialize the very large general automaton.

**Sources**

1. E. Lupercio, [The arithmetic of sandpile avalanches on the square lattice](https://arxiv.org/abs/2612.09288v1), Theorem 1.1, §2, Examples 5.5 and 9.1 and §9.
2. X. Zhang and Z. Cui, [Finite certificates for unbounded sandpile waves](https://github.com/DelicateNorman/pinned-sandpile-waves/blob/16d755ab4a63c0292daf8ea414df555e557c3501/proof.md), §§10–13, [proposal #3091][Q].
3. A. Fey, L. Levine and Y. Peres, [Growth rates and explosions in sandpiles](https://arxiv.org/abs/0901.3805v2), background criteria in §4.

OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, proofs, programming, verification and writing. The contributors provided supervision and computing resources equally.

[Q]: https://github.com/OpenRSI-Foundation/physics-commons/issues/3091
