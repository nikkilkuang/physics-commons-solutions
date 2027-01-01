# applies the MINOR points of reviews R1 and R2 to drafts/strict_v2.md; every replacement must match exactly once
p='drafts/strict_v2.md'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a)
    assert c==n, (c,a[:90])
    s=s.replace(a,b)
# R1 M2
rep('- "`∂M` is not enclosed by a family of immersed minimal spheres", with free topology;',
    '- "`∂M` is not enclosed by a family of immersed minimal spheres", with free topology (for infinite families see the remark after Lemma 2.7);')
# R1 M6 + A1
rep('where `0 < r_1 <= r_0` is so small','where `0 < r_1 < r_0` is so small')
rep('`-r_1 < r < 0`. This is a smooth manifold; removing the collar shows',
    '`-r_1 < r < 0`. This is a smooth manifold (it is Hausdorff: if glued points with parameters `(x_n,r_n)` converge in `S^2×[0,1)` and in `𝒪`, then `r_n -> r ∈ [-r_1,0)`, and the limit in `𝒪` is `E(x,r) ∈ D_t`; as `𝒪 ∩ D_t = E(S^2×(-r_1,0))` and `E` is injective on `S^2×(-r_0,0)`, `r > -r_1`, so both limits are identified); removing the collar shows')
# R1 M4
rep('over `S_2 ⊃ 𝒱_2`, so `H - H(g¹)','over `S_2`, and `S_2 ⊃ 𝒱_2`, because `U ∩ 𝒱 = ∅` (`Y = ν` near `𝒱`, `Y = 0` near `Ū_*`, and `𝒩` does not meet `𝒱^+`); so `H - H(g¹)')
# R1 M5 + A2
rep('that points from the one component to the other; it is continuous. So `ν̂ = τ × n`',
    'that points from the one component to the other. It is continuous: if `V^-(y) ⊂ W_a`, `V^+(y) ⊂ W_b`, then for `y\' ∈ Γ` near `y` the two sides at `y\'` are contained in `V^-(y)` and `V^+(y)`, so the ordered pair of components is locally constant along `Γ`. So `ν̂ = τ × n`')
# R1 M8
rep('For small `t`, `g^{ϱϱ} >= 1/2` in the chart.','In the chart `g^{ϱϱ} = 1+|d_xI|² >= 1`.')
# R1 M3
rep('Then `H(p)+H(q) <= 0` at some contact, or (a2) fails;','Then `H(p)+H(q) = 0` at some contact (the sum is never negative at a contact, by the proof of Lemma 2.1(iv)), or (a2) fails;')
# R2 m1
rep('`P_1 = V_- \\ (S_- ∪ int O_ε)`, with the metric `(u∘F_V)⁴F_V^*δ`.',
    '`P_1 = V_- \\ (S_- ∪ int O_ε)`, with the metric `(u∘F_V)⁴F_V^*δ`; here `O_ε`, `𝒮_ε` and the rays `R_x` below are taken in the sheet `R^3 \\ U_-^ε` of `V_-`, not in the finger `J` (whose image may enter `B_1`).')
# R2 m2
rep('This is false for `ε < ε_1 := 1/(7C_2)`.','This is false for `ε < 1/(7C_2)`; let `ε_1` be the minimum of `1/(7C_2)` and of the thresholds used so far (injectivity of `(p,t) -> p-tν(p)` for `t <= 7ε`, (3.1)); all are class constants.')
# R2 m7
rep('**Step 7 (`D` is a minimal disc).** A curve in `X`','**Step 7 (`D` is a minimal disc).** The depth `t`, extended by `0` off `S`, is a Lipschitz function on `X` with constant `<= 1` (also along `Y` where `χ -> 0`, because `t <= 6εχ`). A curve in `X`')
# R2 m5
rep('By (3.8) `𝒮_{1,ε}` is star-shaped with respect to `p_ε`. For','By (3.8) `𝒮_{1,ε}` is star-shaped with respect to `p_ε` (for the profile curve in polar coordinates `(ϱ,ϑ)` about `p`, `<n_O,x-p> = ϱ²|dϑ/ds|` up to a fixed sign, so `ϑ` is strictly monotone on the arc and on the top; the points of part 1 lie in other directions, except near the common end point). For')
# R2 m4
rep('Let `|q_Q| <= q_1`','(`q_Q` is bounded: `N_c \\ spt S_0` has finitely many components `G_i`, whose closures have finite inner diameter; a path of bounded length in `G_i`, lifted from a fixed point, stays in finitely many copies, so `k̃`, and with it `q_Q`, varies by a bounded amount on `G_i`.) Let `|q_Q| <= q_1`')
# R2 m8
rep('equal to `P` away from `∂D`, and','equal to `P` away from `∂D` (the change takes place in `{|z| < 4.5ε}`, so `P_1 ⊂ P_2`), and')
# R2 m3
rep('(The metrics are uniformly equivalent to the flat one on these sets.)','(`ω_ε = (u∘F_V)w >= 1`, so the flat perimeter of `Z_j` is `<= area(∂Z_j)`; the volumes here are flat volumes.)')
# R2 m6
rep('**Step 2 (barriers).** *There is','**Step 2 (barriers).** (Order of choices: `ε`, then `ς` and `N`, then `z_*`, which depends on `N`; nothing later depends on `1-b(z_*)`.) *There is')
open(p,'w',encoding='utf-8').write(s)
print('ok')
