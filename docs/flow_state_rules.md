# CogniStream – Flow-State Detection Rules

## 1. Purpose

The purpose of flow-state detection is to analyze developer activity events and identify coding sessions, uninterrupted coding blocks and potential context switches.

The system uses recorded activity events as indicators. It does not directly measure a developer's psychological or mental state.

## 2. Event Classification

| Event Type | Category | Meaning |
|---|---|---|
| coding_started | Coding | Starts a coding session |
| code_edit | Coding | Records code editing activity |
| coding_stopped | Coding | Ends a coding session |
| message | Communication | Records a team message |
| mention | Communication | Records a direct mention |
| commit | Repository | Records a code commit |
| pull_request | Repository | Records a pull request action |

## 3. Coding Session Rules

1. A coding session begins when a `coding_started` event is recorded.
2. A coding session ends when a matching `coding_stopped` event is recorded.
3. Code-edit events occurring between these boundaries are counted as coding activity.
4. Session duration is calculated using the difference between the start and stop timestamps.
5. Incomplete sessions without a matching stop event must be identified separately.

## 4. Uninterrupted Coding Block Rules

1. An uninterrupted coding block is a period of coding activity without a detected context switch.
2. Communication events occurring during a coding session are marked as potential context switches.
3. Repository events are recorded separately and are not automatically treated as interruptions.
4. A potential context switch does not prove that the developer stopped coding.
5. Exact uninterrupted durations will be calculated after implementing and validating the session and context-switch logic.

## 5. Context-Switch Detection

The following events are considered potential context-switch indicators:

- Slack messages.
- Direct mentions.
- Other activity from a different application during a coding session.

The system records the event type and timestamp to identify when a potential context switch occurred.

## 6. Initial Sample Data Observation

The current sample dataset contains:

- 1 coding session.
- 3 IDE events.
- 2 communication events.
- 2 repository events.
- 7 total events.

The observed coding session starts at 04:00 and stops at 06:00 on the recorded date.

Two communication events occurred during this session.

## 7. Limitations

- Current data contains only seven sample events.
- Communication activity does not necessarily mean coding was interrupted.
- No actual mental or psychological state is measured.
- More event records are required to validate flow-state and context-switch metrics.
- Detection thresholds will be refined during implementation and testing.

## 8. Future Implementation

The rules will be implemented using Python and Polars, with SQL queries for event ordering and session analysis. The resulting metrics will support the CogniStream analytics dashboard.