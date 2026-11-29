# An infinite family of trihexagonal shell counterexamples

Triviality published a connected 23-cell shell around a 31-cell hole on September 20, 2026. The same construction works at every integer radius $r\ge 1$. Its hole and shell sizes are

$$
n_r=9r^2-3r+1,\qquad s_r=12r-1.
$$

For every $r\ge 2$ the hole exceeds the capacity $\lfloor(s_r^2+6)/18\rfloor$ proposed in OEIS A395802. These counts describe one family of shells. In particular, they give the bound $a(n_r)\le s_r$ for the minimum shell size. [Original radius-two construction](https://github.com/sharonbasovich/norththehackers/blob/5d1ab5953561468ede0175476ed2f0c98ed80995/apps/web/lib/published-proofs.ts) · [OEIS definition and conjecture](https://oeis.org/A395802)

## Construction

Identify each hexagonal cell with a vertex of the triangular lattice, and each triangular cell with a unit face. Two cells share a side exactly when one is a vertex of the other's face. Let $P_r$ be the closed lattice hexagon of side length $r$ centered at the origin. Its lattice points form the ball of graph radius $r$.

- Take as the hole all strictly interior vertices and all unit faces contained in $P_r$.
- Take as the shell all boundary vertices. Each unit boundary edge has one incident face on the outside. Include all but one of these outside faces in the shell.

## Why this encloses a connected hole

The strict interior vertices form the connected ball of radius $r-1$. Neighboring vertices in that ball are joined through an incident face of the hole. Each inside face touches at least one interior vertex: the boundary vertices induce a cycle of length $6r$ in the triangular lattice, so no three form a unit face. To see the cycle property, in axial coordinates the side $x=r$ has vertices $(r,y)$ with $-r\le y\le 0$. At an interior point of this side the only neighbors on the rim are its two neighbors along the side. At either endpoint they are the two neighbors along the incident sides. The other sides follow by rotation.

The shell is an alternating path through all boundary vertices, joined by the retained outer faces. Every face incident to a strictly interior vertex lies inside $P_r$. Every vertex of an inside face is interior or on the boundary. Thus every neighbor of the hole outside the hole belongs to the shell.

The exterior is connected in the infinite tiling. For each $j\ge r+1$, take the outside face on every edge of the radius-$j$ rim. It joins consecutive rim vertices to one another and to its third vertex on the next rim. These faces lie entirely outside the construction, so all exterior vertices are in one component. Every remaining exterior face has a vertex outside $P_r$, since a face with all three vertices in the convex hexagon is contained in it. This attaches every exterior face to that same component.

## Counts and violation of the bound

The interior contains $1+\sum_{j=1}^{r-1}6j=1+3r(r-1)$ vertices. Dividing $P_r$ into six equilateral sectors gives $6r^2$ unit faces. The shell contains $6r$ boundary vertices and $6r-1$ outer faces. These counts give the stated formulas. For $r\ge 2$,

$$
18n_r-(s_r^2+6)=18r^2-30r+11=6r(3r-5)+11>0.
$$

| Radius $r$ | Shell $s_r$ | Hole $n_r$ | Proposed capacity |
|---:|---:|---:|---:|
| 2 | 23 | 31 | 29 |
| 3 | 35 | 73 | 68 |
| 4 | 47 | 133 | 123 |

Finally $s_r/\sqrt{n_r}\to4$, so $\limsup_{r\to\infty}a(n_r)/\sqrt{n_r}\le4$. This also rules out the asymptotic equivalence $a(n)\sim\sqrt{18n}$.

The [coordinate verifier](verify_trihexagonal_shell_family.py) enumerates sample radii using vertex–face incidence. It checks counts, complete boundary coverage, connectivity of both sets and connectivity of the exterior in a larger finite patch. The ring argument above covers the infinite exterior.
