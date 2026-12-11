/-
Lecture III, Non-conceptual Content (pp. 46–65), and Afterword Part II (pp. 162–174).

A finite standing vocabulary misses a shade. Evans reads that miss as
non-conceptual content. A content outside the rational repertoire cannot justify,
and placing it in a justificatory relation is the Myth of the Given. The
demonstrative concept "that shade" matches the shade while the sample is present.
Afterword Part II: the capacity may lapse when the sample is gone. The lapse does
not justify, and it does not make the present experience non-conceptual.
-/

import MindAndWorld.Core
import MindAndWorld.Oscillation

namespace MindAndWorld

inductive ConceptKind where
  | standing
  | demonstrative
  deriving DecidableEq, Repr

structure Percept (n : Nat) where
  shade : Fin n
  kind : ConceptKind
  samplePresent : Bool
  inRepertoire : Bool
  deriving DecidableEq, Repr

/-- Evans's state: a presented shade with no concept of it in the repertoire. -/
def evans (n : Nat) (s : Fin n) : Percept n where
  shade := s
  kind := .standing
  samplePresent := true
  inRepertoire := false

/-- "That shade": in the repertoire exactly while the sample is present. -/
def demonstrative (n : Nat) (s : Fin n) (present : Bool) : Percept n where
  shade := s
  kind := .demonstrative
  samplePresent := present
  inRepertoire := present

/-- Any standing vocabulary of size `k` misses a shade on a palette of size `k + 1`. -/
theorem repertoire_misses_a_shade (k : Nat) :
    ∃ missed : Fin (k + 1), ∀ named : Fin k, named.val ≠ missed.val := by
  refine ⟨⟨k, Nat.lt_succ_self k⟩, ?_⟩
  intro named heq
  have hlt : named.val < k := named.isLt
  rw [heq] at hlt
  exact Nat.lt_irrefl _ hlt

/-- Justification requires the content to sit in the subject's rational repertoire. -/
abbrev canJustify {n : Nat} (p : Percept n) : Prop := p.inRepertoire = true

/-- A presented content outside the repertoire. That is the Given's shape. -/
abbrev givenImpact {n : Nat} (p : Percept n) : Prop :=
  p.samplePresent = true ∧ p.inRepertoire = false

theorem nonconceptual_cannot_justify {n : Nat} (p : Percept n) (h : p.inRepertoire = false) :
    ¬ canJustify p := by
  intro hc
  unfold canJustify at hc
  rw [h] at hc
  cases hc

theorem evans_is_given {n : Nat} (s : Fin n) : givenImpact (evans n s) :=
  ⟨rfl, rfl⟩

theorem evans_cannot_justify {n : Nat} (s : Fin n) : ¬ canJustify (evans n s) :=
  nonconceptual_cannot_justify (evans n s) rfl

theorem given_relapses {n : Nat} (p : Percept n) (h : givenImpact p) :
    ¬ canJustify p :=
  nonconceptual_cannot_justify p h.2

theorem demonstrative_resolution {n : Nat} (s : Fin n) :
    (demonstrative n s true).kind = .demonstrative ∧
      (demonstrative n s true).shade = s ∧
      canJustify (demonstrative n s true) ∧
      ¬ givenImpact (demonstrative n s true) := by
  refine ⟨rfl, rfl, rfl, ?_⟩
  intro h
  cases h.2

/-- The missed shade is capturable by a demonstrative concept, at the same grain. -/
theorem demonstrative_covers_the_missed (k : Nat) :
    ∃ s : Fin (k + 1),
      (∀ named : Fin k, named.val ≠ s.val) ∧
        canJustify (demonstrative (k + 1) s true) ∧
        (demonstrative (k + 1) s true).shade = s := by
  rcases repertoire_misses_a_shade k with ⟨s, hs⟩
  exact ⟨s, hs, rfl, rfl⟩

/-- Afterword Part II: without the sample, the recognitional capacity is gone. -/
theorem demonstrative_lapses {n : Nat} (s : Fin n) :
    (demonstrative n s false).inRepertoire = false ∧
      ¬ canJustify (demonstrative n s false) :=
  ⟨rfl, nonconceptual_cannot_justify _ rfl⟩

theorem lapse_does_not_justify {n : Nat} (s : Fin n) :
    ¬ canJustify (demonstrative n s false) :=
  (demonstrative_lapses s).2

/-- The lapse is later. While the sample is present the content is conceptual. -/
theorem present_demonstrative_is_conceptual {n : Nat} (s : Fin n) :
    canJustify (demonstrative n s true) ∧ ¬ canJustify (demonstrative n s false) :=
  ⟨rfl, lapse_does_not_justify s⟩

def perceptEpisode {n : Nat} (p : Percept n) : Episode where
  conceptual := p.inRepertoire
  mode := .passive
  worldDirected := p.samplePresent

/-- Asking a Given percept to justify builds a framework that is the Myth. -/
def perceptFramework {n : Nat} (p : Percept n) : Framework Unit Unit where
  experience := fun _ => perceptEpisode p
  judgment := fun _ =>
    { conceptual := true, mode := .active, worldDirected := true }
  justifies := fun _ _ => p.samplePresent && !p.inRepertoire
  impacts := fun _ _ => p.samplePresent
  external := fun _ => true

theorem given_percept_is_myth {n : Nat} (p : Percept n) (h : givenImpact p) :
    mythOfTheGiven (perceptFramework p) := by
  refine ⟨(), (), ?_, ?_⟩
  · exact h.2
  · unfold perceptFramework
    rw [h.1, h.2]
    rfl

end MindAndWorld
