# CCDV-P: Claude Certified Developer, Professional

Lab code for the CoderLipi full course: 69 lessons and 8 domain labs, 77 Python files, one per chapter of the video.

## Run a lab

You need Python 3.10 or newer. No API key and no packages to install.

```
cd labs/d2-08-idempotency-and-safe-retries
python idempotency.py
```

## Exam at a glance

| | |
|---|---|
| Items | 70 (60 scored) |
| Time | 120 minutes |
| Pass mark | 720 on a scale of 100 to 1,000 |
| Fee | $175 USD |
| Valid for | 12 months |

From the official exam guide v1.0, November 2026. Check the official exam page before you book.

## Domain 1: Advanced agent architecture and orchestration (17%)

| Lesson | Topic | Video time | Code |
|---|---|---|---|
| 1.1 | Pick the architecture | 0:00:58 | [pick.py](labs/d1-01-pick-the-architecture/pick.py) |
| 1.2 | The agent loop and hard limits | 0:08:12 | [loop.py](labs/d1-02-the-agent-loop-and-hard-limits/loop.py) |
| 1.3 | Orchestrator and subagents | 0:15:28 | [agents.py](labs/d1-03-orchestrator-and-subagents/agents.py) |
| 1.4 | Cost and limits in agent trees | 0:21:47 | [cost.py](labs/d1-04-cost-and-limits-in-agent-trees/cost.py) |
| 1.5 | Durable execution and sessions | 0:28:26 | [durable.py](labs/d1-05-durable-execution-and-sessions/durable.py) |
| 1.6 | Context architecture | 0:35:11 | [context.py](labs/d1-06-context-architecture/context.py) |
| 1.7 | Tool surface and approval gates | 0:42:47 | [gate.py](labs/d1-07-tool-surface-and-approval-gates/gate.py) |
| 1.8 | Long-running agents | 0:49:33 | [nights.py](labs/d1-08-long-running-agents/nights.py) |
| 1.9 | Workflow or agent | 0:56:19 | [decide.py](labs/d1-09-workflow-or-agent/decide.py) |
| 1 lab | Lab: Help Desk orchestrator | 1:02:54 | [orchestrator.py](labs/d1-lab-help-desk-orchestrator/orchestrator.py) |

## Domain 2: Production integration, reliability and knowledge grounding (20%)

| Lesson | Topic | Video time | Code |
|---|---|---|---|
| 2.1 | Read the error | 1:09:37 | [errors.py](labs/d2-01-read-the-error/errors.py) |
| 2.2 | Retries timeouts and streams | 1:16:24 | [retries.py](labs/d2-02-retries-timeouts-and-streams/retries.py) |
| 2.3 | Rate limits capacity and ramp | 1:23:08 | [limits.py](labs/d2-03-rate-limits-capacity-and-ramp/limits.py) |
| 2.4 | Fallbacks and degrading | 1:30:06 | [fallbacks.py](labs/d2-04-fallbacks-and-degrading/fallbacks.py) |
| 2.5 | Throughput at scale | 1:37:09 | [throughput.py](labs/d2-05-throughput-at-scale/throughput.py) |
| 2.6 | Production MCP | 1:44:05 | [mcp_change.py](labs/d2-06-production-mcp/mcp_change.py) |
| 2.7 | Knowledge grounding | 1:51:32 | [rag_cite.py](labs/d2-07-knowledge-grounding/rag_cite.py) |
| 2.8 | Idempotency and safe retries | 1:58:53 | [idempotency.py](labs/d2-08-idempotency-and-safe-retries/idempotency.py) |
| 2.9 | Cloud platforms and gateways | 2:05:49 | [router.py](labs/d2-09-cloud-platforms-and-gateways/router.py) |
| 2.10 | Queues backpressure and quotas | 2:13:08 | [quotas.py](labs/d2-10-queues-backpressure-and-quotas/quotas.py) |
| 2.11 | Progressive delivery | 2:20:43 | [canary.py](labs/d2-11-progressive-delivery/canary.py) |
| 2 lab | Lab: Help Desk chaos test | 2:28:29 | [helpdesk_chaos.py](labs/d2-lab-help-desk-chaos-test/helpdesk_chaos.py) |

## Domain 3: Observability and production monitoring (12%)

| Lesson | Topic | Video time | Code |
|---|---|---|---|
| 3.1 | Traces, metrics, logs | 2:34:52 | [pillars.py](labs/d3-01-traces-metrics-logs/pillars.py) |
| 3.2 | SDK tracing | 2:41:51 | [sdk_tracing.py](labs/d3-02-sdk-tracing/sdk_tracing.py) |
| 3.3 | API tracing | 2:47:50 | [api_tracing.py](labs/d3-03-api-tracing/api_tracing.py) |
| 3.4 | Counting tokens from spans | 2:54:15 | [count_tokens.py](labs/d3-04-counting-tokens-from-spans/count_tokens.py) |
| 3.5 | Agent SDK telemetry | 2:59:53 | [agent_telemetry.py](labs/d3-05-agent-sdk-telemetry/agent_telemetry.py) |
| 3.6 | SLIs, SLOs and alerts | 3:06:54 | [slis.py](labs/d3-06-slis-slos-and-alerts/slis.py) |
| 3.7 | Drift and silent regressions | 3:12:46 | [drift.py](labs/d3-07-drift-and-silent-regressions/drift.py) |
| 3.8 | Trace analysis at scale | 3:19:03 | [trace_search.py](labs/d3-08-trace-analysis-at-scale/trace_search.py) |
| 3 lab | Lab: Help Desk observability | 3:24:26 | [observe.py](labs/d3-lab-help-desk-observability/observe.py) |

## Domain 4: Advanced debugging and incident response (10%)

| Lesson | Topic | Video time | Code |
|---|---|---|---|
| 4.1 | The diagnosis method | 3:30:40 | [diagnose.py](labs/d4-01-the-diagnosis-method/diagnose.py) |
| 4.2 | Loops and runaway cost | 3:36:43 | [loops.py](labs/d4-02-loops-and-runaway-cost/loops.py) |
| 4.3 | Model-change breakages | 3:43:12 | [migrate.py](labs/d4-03-model-change-breakages/migrate.py) |
| 4.4 | Quality regressions without errors | 3:49:45 | [abtest.py](labs/d4-04-quality-regressions-without-errors/abtest.py) |
| 4.5 | Incident response runbook | 3:55:55 | [runbook.py](labs/d4-05-incident-response-runbook/runbook.py) |
| 4.6 | Safe replay with production data | 4:02:08 | [replay.py](labs/d4-06-safe-replay-with-production-data/replay.py) |
| 4.7 | Blameless postmortems and the learning loop | 4:08:04 | [postmortem.py](labs/d4-07-blameless-postmortems-and-the-learning-loop/postmortem.py) |
| 4 lab | Lab: Help Desk incident game | 4:13:33 | [incident.py](labs/d4-lab-help-desk-incident-game/incident.py) |

## Domain 5: Evaluation engineering and quality assurance (12%)

| Lesson | Topic | Video time | Code |
|---|---|---|---|
| 5.1 | The eval vocabulary | 4:19:03 | [harness.py](labs/d5-01-the-eval-vocabulary/harness.py) |
| 5.2 | Real failures dataset | 4:25:37 | [dataset.py](labs/d5-02-real-failures-dataset/dataset.py) |
| 5.3 | Graders | 4:32:05 | [graders.py](labs/d5-03-graders/graders.py) |
| 5.4 | The judge | 4:38:37 | [judge.py](labs/d5-04-the-judge/judge.py) |
| 5.5 | Randomness | 4:45:19 | [passk.py](labs/d5-05-randomness/passk.py) |
| 5.6 | Release gates | 4:51:53 | [gate.py](labs/d5-06-release-gates/gate.py) |
| 5.7 | Online quality | 4:58:08 | [online.py](labs/d5-07-online-quality/online.py) |
| 5.8 | Honest evals | 5:04:49 | [honest_eval.py](labs/d5-08-honest-evals/honest_eval.py) |
| 5 lab | Lab: Gate the support agent | 5:10:49 | [supportgate.py](labs/d5-lab-gate-the-support-agent/supportgate.py) |

## Domain 6: Cost and latency optimization at scale (8%)

| Lesson | Topic | Video time | Code |
|---|---|---|---|
| 6.1 | Measure first | 5:16:40 | [costmeter.py](labs/d6-01-measure-first/costmeter.py) |
| 6.2 | Prompt caching | 5:23:26 | [cachesim.py](labs/d6-02-prompt-caching/cachesim.py) |
| 6.3 | Cache misses | 5:30:18 | [missdiag.py](labs/d6-03-cache-misses/missdiag.py) |
| 6.4 | Model and effort | 5:37:18 | [effortpick.py](labs/d6-04-model-and-effort/effortpick.py) |
| 6.5 | Batch API | 5:44:58 | [batchsim.py](labs/d6-05-batch-api/batchsim.py) |
| 6.6 | Output tokens | 5:51:58 | [outputcap.py](labs/d6-06-output-tokens/outputcap.py) |
| 6.7 | Rate limits | 5:59:50 | [triage429.py](labs/d6-07-rate-limits/triage429.py) |
| 6.8 | Latency | 6:07:11 | [latencysim.py](labs/d6-08-latency/latencysim.py) |
| 6.9 | Fleet cost | 6:14:41 | [fleet_cost.py](labs/d6-09-fleet-cost/fleet_cost.py) |
| 6 lab | Lab: Cheaper support agent | 6:21:47 | [cheaper.py](labs/d6-lab-cheaper-support-agent/cheaper.py) |

## Domain 7: Runtime guardrails and production security (11%)

| Lesson | Topic | Video time | Code |
|---|---|---|---|
| 7.1 | Two threat models | 6:28:19 | [threatsort.py](labs/d7-01-two-threat-models/threatsort.py) |
| 7.2 | Screening user input | 6:35:35 | [screen.py](labs/d7-02-screening-user-input/screen.py) |
| 7.3 | Indirect injection | 6:42:22 | [wrap.py](labs/d7-03-indirect-injection/wrap.py) |
| 7.4 | Refusals | 6:49:12 | [refusal.py](labs/d7-04-refusals/refusal.py) |
| 7.5 | Deny-first permissions | 6:56:01 | [permit.py](labs/d7-05-deny-first-permissions/permit.py) |
| 7.6 | Sandboxes and isolation | 7:03:28 | [layers.py](labs/d7-06-sandboxes-and-isolation/layers.py) |
| 7.7 | Secrets and identity | 7:10:17 | [proxy.py](labs/d7-07-secrets-and-identity/proxy.py) |
| 7.8 | Audit and red-teaming | 7:16:47 | [audit.py](labs/d7-08-audit-and-red-teaming/audit.py) |
| 7.9 | The lethal trifecta | 7:23:44 | [trifecta.py](labs/d7-09-the-lethal-trifecta/trifecta.py) |
| 7 lab | Lab: Attack the support agent | 7:32:10 | [attack.py](labs/d7-lab-attack-the-support-agent/attack.py) |

## Domain 8: Agent fleet operations for software delivery (10%)

| Lesson | Topic | Video time | Code |
|---|---|---|---|
| 8.1 | Headless Claude Code | 7:37:56 | [pipeline_gate.py](labs/d8-01-headless-claude-code/pipeline_gate.py) |
| 8.2 | GitHub Actions | 7:44:23 | [workflow_check.py](labs/d8-02-github-actions/workflow_check.py) |
| 8.3 | Securing CI | 7:50:40 | [ci_trust.py](labs/d8-03-securing-ci/ci_trust.py) |
| 8.4 | Parallel agents | 7:57:14 | [parallel_plan.py](labs/d8-04-parallel-agents/parallel_plan.py) |
| 8.5 | AI code review | 8:03:25 | [review_gate.py](labs/d8-05-ai-code-review/review_gate.py) |
| 8.6 | Unattended agents | 8:09:31 | [guardrails.py](labs/d8-06-unattended-agents/guardrails.py) |
| 8.7 | Managed config | 8:15:24 | [policy.py](labs/d8-07-managed-config/policy.py) |
| 8.8 | Fleet cost and telemetry | 8:21:21 | [fleet_watch.py](labs/d8-08-fleet-cost-and-telemetry/fleet_watch.py) |
| 8 lab | Lab: Support agent in the pipeline | 8:27:20 | [support_pipeline.py](labs/d8-lab-support-agent-in-the-pipeline/support_pipeline.py) |

---

Independent study material, not affiliated with or endorsed by Anthropic.
