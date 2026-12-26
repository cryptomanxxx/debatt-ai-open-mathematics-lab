/-!
No number of the form 4^a * (8b + 7) is a sum of three squares of natural numbers.
Squares are written as products, so only core Lean is needed.
-/

/-- A square leaves remainder 0, 1 or 4 modulo 8. -/
theorem square_mod_eight (x : Nat) : x * x % 8 = 0 ∨ x * x % 8 = 1 ∨ x * x % 8 = 4 := by
  have h : x % 8 < 8 := Nat.mod_lt _ (by decide)
  rw [Nat.mul_mod]
  generalize x % 8 = r at h ⊢
  revert r
  decide

/-- The square of an even number is 4 times a square; that of an odd number is 1 modulo 4. -/
theorem half_or_odd (x : Nat) : (∃ y, x = 2 * y ∧ x * x = 4 * (y * y)) ∨ x * x % 4 = 1 := by
  rcases Nat.mod_two_eq_zero_or_one x with h | h
  · refine .inl ⟨x / 2, by omega, ?_⟩
    have hx : x = 2 * (x / 2) := by omega
    generalize x / 2 = y at hx
    subst hx
    rw [Nat.mul_mul_mul_comm]
  · right
    have h4 : x % 4 = 1 ∨ x % 4 = 3 := by omega
    rcases h4 with h4 | h4 <;> rw [Nat.mul_mod, h4]

theorem not_sum_of_three_squares (a b x y z : Nat) :
    x * x + y * y + z * z ≠ 4 ^ a * (8 * b + 7) := by
  induction a generalizing x y z with
  | zero =>
    have hx := square_mod_eight x
    have hy := square_mod_eight y
    have hz := square_mod_eight z
    omega
  | succ a ih =>
    intro h
    have h4 : x * x + y * y + z * z = 4 * (4 ^ a * (8 * b + 7)) := by
      rw [h, Nat.pow_succ, Nat.mul_comm (4 ^ a) 4, Nat.mul_assoc]
    -- The sum is divisible by 4, so none of the three squares can be odd.
    rcases half_or_odd x with ⟨u, _, hu⟩ | hx <;>
    rcases half_or_odd y with ⟨v, _, hv⟩ | hy <;>
    rcases half_or_odd z with ⟨w, _, hw⟩ | hz <;>
    first
      | exact ih u v w (by omega)
      | omega
