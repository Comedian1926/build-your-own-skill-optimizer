# 02. Runner

The Runner has one simple job: combine the skill and task into a packet, then send that packet to the model.

The core principle is "fresh context": each call only receives the information needed for the current task. It should not include the output from a previous task.

Build this step:

```bash
python steps/02_run_one_task.py
```

You will see a minimal runner packet. The complete version is `build_runner_packet` in `src/byoso/packets.py`.

After this step, you should have a packet builder that satisfies:

- The packet should include the current skill.
- The packet should include the current task and rubric.
- The packet should specify the expected output format.
- The packet should not include answers from other tasks.

This step reads the state prepared by the previous step and writes runner artifacts under:

```text
runs/step_by_step/
```
