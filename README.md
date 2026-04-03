# Detective Interrogation OpenEnv

Detective Interrogation OpenEnv is a partially observable reinforcement-learning benchmark in which an agent interrogates suspects, tracks rising and falling psychological pressure, uncovers contradictions, and commits to a final accusation under a hard step budget. The true culprit remains hidden inside the environment state, rewards are delayed until the accusation phase, and the agent must act from incomplete testimony, visible stress signals, and evidence fragments rather than direct access to ground truth.

## Why it is unique

This benchmark focuses on strategic social inference instead of navigation or tool use alone. Agents must reason over belief state, decide when to press harder or bluff, adapt to personality-driven psychological transitions, and convert uncertain conversational evidence into a timed accusation. The result is both technically interesting for partially observable RL and memorable to demo, because each run plays like a compact cinematic interrogation scene rather than a sterile control problem.

## Benchmark tasks

- `simple_theft` - A short two-suspect case with an obvious contradiction and a nervous culprit.
- `murder_mystery` - A three-suspect timeline puzzle with misleading testimony and layered social pressure.
- `corporate_espionage` - A four-suspect hard case with conflicting alibis, strategic deception, and the strongest contradiction chain.

## Project structure

```text
.
├── app/
│   └── server.py
├── detective_env/
│   ├── env.py
│   ├── models.py
│   ├── psychology.py
│   └── tasks.py
├── inference.py
├── openenv.yaml
└── Dockerfile
```

## Local run

```bash
pip install -r requirements.txt
uvicorn app.server:app --reload
```

## Docker run

```bash
docker build -t detective-openenv .
docker run -p 7860:7860 detective-openenv
```

## Validation

```bash
openenv validate
python inference.py
```

## API endpoints

- `POST /reset` - Resets the benchmark episode and returns the initial partial observation.
- `POST /step` - Applies one interrogation action and returns the next observation, reward, and terminal flag.
- `GET /state` - Exposes lightweight runtime metadata such as step count and remaining budget without leaking hidden state.

## Future extensions

- Dynamic suspect personalities that evolve across repeated questioning instead of following fixed transition profiles.
- Hidden benchmark generation for procedurally varied cases that preserve evaluator-side secrecy.
- Multi-case episodic evaluation to measure planning consistency across a suite of investigations.
- Theory-of-mind extensions where suspects model the interrogator and adapt their deception strategy over time.
