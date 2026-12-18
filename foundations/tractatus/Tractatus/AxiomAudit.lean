import Tractatus.Model

open Tractatus

-- These commands run during `lake build`. Each listed theorem depends only on
-- `propext` and `Quot.sound`, or on no axioms. Both are part of Lean's kernel.
#print axioms atomic_facts_independent
#print axioms no_inference_from_atomic_fact
#print axioms no_picture_a_priori_true
#print axioms encode_correct
#print axioms n_operator_complete
#print axioms general_form
#print axioms conditional_certainty
#print axioms elem_half
#print axioms elementary_independence_two
#print axioms isTautologyExpr_iff
#print axioms shown_not_said
#print axioms iterate_add
#print axioms iterate_mul
#print axioms exponent_is_number
#print axioms language_limits_world
#print axioms limits_of_speech
#print axioms sayable_iff_not_senseless
#print axioms throw_away_the_ladder
#print axioms tractarian_trichotomy
#print axioms tautology_is_sinnlos_not_unsinnig
#print axioms contradiction_is_sinnlos_not_unsinnig
#print axioms excluded_middle_not_sayable
#print axioms tautology_not_sayable
#print axioms ill_formed_is_unsinnig
#print axioms Model.model_three_classes
#print axioms Model.model_nonvacuous
