"""Deterministic benchmark scenario factories for Detective Interrogation OpenEnv."""

from typing import List

from detective_env.models import Evidence, EnvironmentState, Suspect

__all__ = ["simple_theft", "murder_mystery", "corporate_espionage"]


_SIMPLE_THEFT_EVIDENCE: List[Evidence] = [
    Evidence(
        clue_id="gallery-cctv-01",
        description=(
            "A grainy CCTV frame catches Lena's reflection in the east gallery glass, "
            "the stolen silver watch glinting in her hand after she claimed to be in the office."
        ),
        linked_suspect="Lena Mercer",
        contradiction_strength=0.95,
    )
]

_MURDER_MYSTERY_EVIDENCE: List[Evidence] = [
    Evidence(
        clue_id="stage-door-log-02",
        description=(
            "The electronic stage-door log shows the master key opening the dressing corridor "
            "seven minutes after Selene said she had already driven away."
        ),
        linked_suspect="Selene Ward",
        contradiction_strength=0.83,
    ),
    Evidence(
        clue_id="rain-soaked-program-03",
        description=(
            "A theatre program found in Selene's passenger seat is soaked by the first burst of rain, "
            "pinning her car outside the theatre after the victim's estimated time of death."
        ),
        linked_suspect="Selene Ward",
        contradiction_strength=0.87,
    ),
]

_CORPORATE_ESPIONAGE_EVIDENCE: List[Evidence] = [
    Evidence(
        clue_id="vault-access-07",
        description=(
            "The secure vault log records Lucian's token opening the prototype archive "
            "ninety seconds before the blackout swallowed the cameras."
        ),
        linked_suspect="Lucian Krell",
        contradiction_strength=0.89,
    ),
    Evidence(
        clue_id="elevator-recovery-08",
        description=(
            "Recovered elevator telemetry shows a restricted trip from the archive to the executive floor, "
            "matching Lucian's clearance while he claimed to be in the atrium."
        ),
        linked_suspect="Lucian Krell",
        contradiction_strength=0.92,
    ),
    Evidence(
        clue_id="dead-phone-ping-09",
        description=(
            "Although Victor said his phone died, the internal network captured a spoofed hotspot relay "
            "using Lucian's handset near the boardroom at the exact moment the dossier was copied."
        ),
        linked_suspect="Lucian Krell",
        contradiction_strength=0.94,
    ),
    Evidence(
        clue_id="witness-statement-10",
        description=(
            "A shaken overnight cleaner remembers Lucian leaving the executive stairwell with wet cuffs "
            "and a smile too calm for a building in crisis."
        ),
        linked_suspect="Lucian Krell",
        contradiction_strength=0.78,
    ),
]


def simple_theft() -> EnvironmentState:
    """Build an easy two-suspect theft scenario with an obvious contradiction."""

    suspects: List[Suspect] = [
        Suspect(
            name="Lena Mercer",
            is_culprit=True,
            stress=0.82,
            confidence=0.31,
            lies=[
                "I never went near the east gallery after the lights dimmed.",
                "The silver watch was already missing when I locked up.",
            ],
            alibi="She claims she spent the entire closing hour balancing receipts in the front office.",
            personality="nervous",
        ),
        Suspect(
            name="Caleb Frost",
            is_culprit=False,
            stress=0.22,
            confidence=0.86,
            lies=[],
            alibi="He says he stayed in the loading bay signing for a late flower delivery until the alarm was armed.",
            personality="confident",
        ),
    ]

    return EnvironmentState(
        suspects=suspects,
        current_index=0,
        step_count=0,
        max_steps=5,
        clues_found=[],
        accusation_made=False,
        solved=False,
    )


def murder_mystery() -> EnvironmentState:
    """Build a medium-difficulty murder case with a timeline conflict and misdirection."""

    suspects: List[Suspect] = [
        Suspect(
            name="Adrian Pike",
            is_culprit=False,
            stress=0.68,
            confidence=0.58,
            lies=[
                "I told the victim I was leaving before the final curtain call.",
            ],
            alibi=(
                "He insists he spent the last half hour on the theatre roof smoking alone, "
                "even though no one can place him there."
            ),
            personality="emotional",
        ),
        Suspect(
            name="Selene Ward",
            is_culprit=True,
            stress=0.41,
            confidence=0.79,
            lies=[
                "The victim was already dead when I left the dressing corridor.",
                "I never touched the stage manager's master key.",
            ],
            alibi=(
                "She says she went straight from wardrobe to her car before the storm started "
                "and never returned backstage."
            ),
            personality="manipulative",
        ),
        Suspect(
            name="Tomas Reed",
            is_culprit=False,
            stress=0.33,
            confidence=0.74,
            lies=[],
            alibi=(
                "He claims he remained in the orchestra pit cataloging damaged sheet music "
                "while police sirens gathered outside."
            ),
            personality="confident",
        ),
    ]

    return EnvironmentState(
        suspects=suspects,
        current_index=0,
        step_count=0,
        max_steps=6,
        clues_found=[],
        accusation_made=False,
        solved=False,
    )


def corporate_espionage() -> EnvironmentState:
    """Build a hard four-suspect espionage case with layered lies and a dense clue chain."""

    suspects: List[Suspect] = [
        Suspect(
            name="Nina Sorel",
            is_culprit=False,
            stress=0.29,
            confidence=0.81,
            lies=[],
            alibi=(
                "She says she stayed in the chilled prototype lab calibrating a failed battery cell "
                "until security cleared the floor."
            ),
            personality="cold",
        ),
        Suspect(
            name="Victor Hale",
            is_culprit=False,
            stress=0.47,
            confidence=0.67,
            lies=[
                "My phone died before the emergency board call started.",
            ],
            alibi=(
                "He claims he was locked in a video conference booth reviewing merger notes "
                "and missed the panic on the trading floor."
            ),
            personality="confident",
        ),
        Suspect(
            name="Priya Daman",
            is_culprit=False,
            stress=0.56,
            confidence=0.63,
            lies=[
                "I only entered the archive once to fetch old patent binders.",
            ],
            alibi=(
                "She says she drifted between legal archives and the cafeteria, "
                "trying to piece together who leaked the design brief."
            ),
            personality="manipulative",
        ),
        Suspect(
            name="Lucian Krell",
            is_culprit=True,
            stress=0.38,
            confidence=0.88,
            lies=[
                "I never stepped onto the executive floor after lunch.",
                "The vault access token was still in my desk drawer all evening.",
                "Nina was the last one with the prototype dossier, not me.",
            ],
            alibi=(
                "He claims he spent the entire blackout in the public atrium, visible to investors, "
                "while staff scrambled upstairs."
            ),
            personality="manipulative",
        ),
    ]

    return EnvironmentState(
        suspects=suspects,
        current_index=0,
        step_count=0,
        max_steps=8,
        clues_found=[],
        accusation_made=False,
        solved=False,
    )
