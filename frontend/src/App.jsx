
import { useEffect, useState } from "react";
import "./App.css";

import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
  Legend,
} from "recharts";

import {
  getEvents,
  getSourceAnalytics,
  getEventTypeAnalytics,
  getAnalyticsSummary,
  getFlowMetrics,
} from "./services/api";

const COLORS = ["#7256d8", "#0da99b", "#ed9840"];

function App() {
  const [events, setEvents] = useState([]);
  const [summary, setSummary] = useState({
    total_events: 0,
    unique_developers: 0,
  });
  const [sourceData, setSourceData] = useState([]);
  const [eventTypeData, setEventTypeData] = useState([]);
  const [flowMetrics, setFlowMetrics] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
  const fetchDashboardData = async (showLoading = false) => {
    try {
      if (showLoading) {
        setLoading(true);
      }

      setError("");

      const [
        eventsResult,
        sourcesResult,
        eventTypesResult,
        summaryResult,
        flowResult,
      ] = await Promise.all([
        getEvents(),
        getSourceAnalytics(),
        getEventTypeAnalytics(),
        getAnalyticsSummary(),
        getFlowMetrics(),
      ]);

      setEvents(eventsResult.events || []);
      setSummary(summaryResult);

      setSourceData(
        (sourcesResult.source_analytics || []).map((item) => ({
          source: item.source,
          events: item.total_events,
        }))
      );

      setEventTypeData(
        (eventTypesResult.event_type_analytics || []).map((item) => ({
          event: item.event_type
            .replaceAll("_", " ")
            .replace(/\b\w/g, (letter) => letter.toUpperCase()),
          count: item.total_events,
        }))
      );

      setFlowMetrics(flowResult.flow_metrics || []);
    } catch (err) {
      console.error("Dashboard API error:", err);
      setError(
        "Unable to load dashboard data. Check that the FastAPI backend is running."
      );
    } finally {
      if (showLoading) {
        setLoading(false);
      }
    }
  };

  // Initial dashboard loading
  fetchDashboardData(true);

  // Refresh data automatically every 30 seconds
  const intervalId = window.setInterval(() => {
    fetchDashboardData(false);
  }, 30000);

  // Stop refreshing when the component is removed
  return () => window.clearInterval(intervalId);
}, []);
  const metrics = [
    { title: "Total Events", value: summary.total_events },
    { title: "Unique Developers", value: summary.unique_developers },
    ...sourceData.map((item) => ({
      title: `${item.source} Events`,
      value: item.events,
    })),
  ];

  const getSourceCount = (source) => {
    const item = sourceData.find(
      (entry) => entry.source.toLowerCase() === source.toLowerCase()
    );
    return item ? item.events : 0;
  };

  // Flow metrics are taken from the actual API response.
  const latestFlow = flowMetrics[0];

  // Context-switch chart values are derived from retrieved event records.
  // These are potential context switches, not confirmed interruptions.
  const contextSwitchEvents = events.filter(
    (event) =>
      event.event_type === "message" ||
      event.event_type === "mention"
  );

  const contextSwitchData = [
    {
      category: "Team Message",
      count: contextSwitchEvents.filter(
        (event) => event.event_type === "message"
      ).length,
    },
    {
      category: "Direct Mention",
      count: contextSwitchEvents.filter(
        (event) => event.event_type === "mention"
      ).length,
    },
  ];

  const codingStartedEvent = events.find(
  (event) => event.event_type === "coding_started"
);

const sessionStart = codingStartedEvent
  ? new Date(codingStartedEvent.timestamp).getTime()
  : null;

  const contextSwitchTimelineData = contextSwitchEvents
    .map((event) => {
      const eventTime = new Date(event.timestamp).getTime();

      return {
        event:
          event.event_type === "mention"
            ? "Direct Mention"
            : "Team Message",
        minutes:
          sessionStart !== null
            ? Math.round((eventTime - sessionStart) / 60000)
            : 0,
      };
    })
    .filter((item) => item.minutes >= 0)
    .sort((a, b) => a.minutes - b.minutes);

  return (
    <main className="dashboard">
      <h1>CogniStream</h1>

      <p className="dashboard-subtitle">
        Developer Flow-State & Cognitive Load Analytics
      </p>

      {loading && (
        <p className="flow-note">Loading dashboard data...</p>
      )}

      {error && (
        <p className="flow-note" role="alert">
          {error}
        </p>
      )}

      {!loading && !error && (
        <>
          <h2>Developer Activity Overview</h2>

          <section className="metrics-grid">
            {metrics.map((item) => (
              <article className="metric-card" key={item.title}>
                <p>{item.title}</p>
                <h2>{item.value}</h2>
              </article>
            ))}
          </section>

          <h2 className="analytics-heading">Activity Analytics</h2>

          <section className="charts-grid">
            <article className="chart-card">
              <h3>Events by Source</h3>

              <ResponsiveContainer width="100%" height={300}>
                <BarChart data={sourceData}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="source" />
                  <YAxis allowDecimals={false} />
                  <Tooltip />
                  <Bar dataKey="events" radius={[6, 6, 0, 0]}>
                    {sourceData.map((entry, index) => (
                      <Cell
                        key={entry.source}
                        fill={COLORS[index % COLORS.length]}
                      />
                    ))}
                  </Bar>
                </BarChart>
              </ResponsiveContainer>
            </article>

            <article className="chart-card">
              <h3>Event Distribution</h3>

              <ResponsiveContainer width="100%" height={300}>
                <PieChart>
                  <Pie
                    data={sourceData}
                    dataKey="events"
                    nameKey="source"
                    cx="50%"
                    cy="50%"
                    outerRadius={95}
                    label
                  >
                    {sourceData.map((entry, index) => (
                      <Cell
                        key={entry.source}
                        fill={COLORS[index % COLORS.length]}
                      />
                    ))}
                  </Pie>
                  <Tooltip />
                  <Legend />
                </PieChart>
              </ResponsiveContainer>
            </article>
          </section>

          <section className="charts-grid event-type-section">
            <article className="chart-card">
              <h3>Developer Event Types</h3>

              <ResponsiveContainer width="100%" height={350}>
                <BarChart
                  data={eventTypeData}
                  layout="vertical"
                  margin={{ left: 20, right: 25 }}
                >
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis type="number" allowDecimals={false} />
                  <YAxis
                    type="category"
                    dataKey="event"
                    width={115}
                    tick={{ fontSize: 11 }}
                  />
                  <Tooltip />
                  <Bar
                    dataKey="count"
                    fill="#7256d8"
                    radius={[0, 6, 6, 0]}
                  />
                </BarChart>
              </ResponsiveContainer>
            </article>
          </section>

          <h2 className="analytics-heading">
            Developer Activity Summary
          </h2>

          <section className="activity-grid">
            <article className="activity-card coding">
              <span>💻</span>
              <h3>Coding Activity</h3>
              <strong>{getSourceCount("IDE")}</strong>
              <p>Recorded IDE events</p>
            </article>

            <article className="activity-card communication">
              <span>💬</span>
              <h3>Communication Activity</h3>
              <strong>{getSourceCount("Slack")}</strong>
              <p>Recorded Slack events</p>
            </article>

            <article className="activity-card repository">
              <span>📁</span>
              <h3>Repository Activity</h3>
              <strong>{getSourceCount("GitHub")}</strong>
              <p>Recorded GitHub events</p>
            </article>
          </section>

          <h2 className="analytics-heading">
            Developer Flow Metrics
          </h2>

          <section className="flow-metrics-grid">
            <article className="metric-card flow-metric-card">
              <p>Coding Session Duration</p>
              <h2>
                {latestFlow
                  ? `${latestFlow.session_duration_minutes} min`
                  : "N/A"}
              </h2>
            </article>

            <article className="metric-card flow-metric-card">
              <p>Coding Events</p>
              <h2>
                {latestFlow
                  ? latestFlow.coding_event_count
                  : "N/A"}
              </h2>
            </article>

            <article className="metric-card flow-metric-card">
              <p>Potential Context Switches</p>
              <h2>
                {latestFlow
                  ? latestFlow.potential_context_switches
                  : "N/A"}
              </h2>
            </article>

            <article className="metric-card flow-metric-card">
              <p>Switches per Hour</p>
              <h2>
                {latestFlow
                  ? latestFlow.potential_switches_per_hour
                  : "N/A"}
              </h2>
            </article>
          </section>

          <p className="flow-note">
            Flow metrics are calculated from the processed sample coding
            session. Messages and mentions are potential context switches,
            not confirmed interruptions.
          </p>

          <section className="charts-grid event-type-section">
            <article className="chart-card">
              <h3>Potential Context Switches by Type</h3>

              <ResponsiveContainer width="100%" height={300}>
                <BarChart data={contextSwitchData}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="category" />
                  <YAxis allowDecimals={false} />
                  <Tooltip />
                  <Bar
                    dataKey="count"
                    fill="#0da99b"
                    radius={[6, 6, 0, 0]}
                  />
                </BarChart>
              </ResponsiveContainer>
            </article>

            <article className="chart-card">
              <h3>Context-Switching Timeline</h3>

              <p className="flow-note">
                Minutes elapsed from the beginning of the coding session.
              </p>

              <ResponsiveContainer width="100%" height={300}>
                <BarChart
                  data={contextSwitchTimelineData}
                  layout="vertical"
                  margin={{ left: 20, right: 25 }}
                >
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis
                    type="number"
                    domain={[0, "auto"]}
                    allowDecimals={false}
                    label={{
                      value: "Minutes from session start",
                      position: "insideBottom",
                      offset: -5,
                    }}
                  />
                  <YAxis
                    type="category"
                    dataKey="event"
                    width={110}
                  />
                  <Tooltip
                    formatter={(value) => [
                      `${value} minutes`,
                      "Event time",
                    ]}
                  />
                  <Bar
                    dataKey="minutes"
                    fill="#7256d8"
                    radius={[0, 6, 6, 0]}
                  />
                </BarChart>
              </ResponsiveContainer>
            </article>
          </section>

          <h2 className="analytics-heading">
            Recent Developer Events
          </h2>

          <section className="chart-card">
            <p>Total records retrieved: {events.length}</p>

            <div style={{ overflowX: "auto" }}>
              <table>
                <thead>
                  <tr>
                    <th>Event ID</th>
                    <th>Source</th>
                    <th>Event Type</th>
                    <th>Timestamp</th>
                  </tr>
                </thead>

                <tbody>
                  {events.map((event) => (
                    <tr key={event.event_id}>
                      <td>{event.event_id}</td>
                      <td>{event.source}</td>
                      <td>{event.event_type}</td>
                      <td>{event.timestamp}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>

          <p className="data-note">
            Data retrieved from FastAPI and ClickHouse. Flow metrics are
            retrieved from processed Parquet data.
          </p>
        </>
      )}
    </main>
  );
}

export default App;
