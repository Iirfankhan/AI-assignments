// The frontend only talks to our backend, never to Supabase or the AI.
const API = "http://127.0.0.1:8000";

const $ = (id) => document.getElementById(id);

// Small helper to create elements. textContent keeps user text from running as HTML.
function el(tag, className = "", text = "") {
  const node = document.createElement(tag);
  node.className = className;
  node.textContent = text;
  return node;
}

async function api(path, method = "GET", body) {
  const response = await fetch(API + path, {
    method,
    headers: body ? { "Content-Type": "application/json" } : {},
    body: body ? JSON.stringify(body) : undefined,
  });
  const data = await response.json();
  if (!response.ok) throw new Error(data.detail);
  return data;
}

function showError(error) {
  $("message").textContent =
    error instanceof TypeError ? "Cannot reach the backend. Is it running?" : error.message;
}

function renderStats(s) {
  const percent = (value) => (value === null ? "–" : value + "%");
  const tiles = [
    ["Total", s.total], ["Pending", s.pending], ["Right", s.right], ["Wrong", s.wrong],
    ["Accuracy", percent(s.accuracy)], ["Avg. confidence", percent(s.average_confidence)],
  ];
  $("stats").replaceChildren(...tiles.map(([label, value]) => {
    const tile = el("div", "stat");
    tile.append(el("strong", "", value), el("span", "", label));
    return tile;
  }));
}

function button(label, className, onClick) {
  const node = el("button", className, label);
  node.onclick = async () => {
    node.disabled = true;
    try {
      await onClick();
      $("message").textContent = "";
      await refresh();
    } catch (error) {
      showError(error);
      node.disabled = false;
    }
  };
  return node;
}

function card(p) {
  const poster = el("div", "poster");
  poster.append(el("h3", "", p.team));

  const meta = el("div", "meta");
  meta.append(el("b", "", p.confidence + "% sure"), el("span", "", "Check on " + p.check_date));

  const bar = el("div", "bar");
  const fill = el("div");
  fill.style.width = p.confidence + "%";
  bar.append(fill);

  const body = el("div", "body");
  body.append(el("span", "badge " + p.outcome, p.outcome.toUpperCase()),
              el("p", "", p.prediction), meta, bar);

  if (p.ai_challenge) {
    const challenge = el("p", "challenge");
    challenge.append(el("b", "", "PLOT TWIST (AI)"), p.ai_challenge);
    body.append(challenge);
  }

  const actions = el("div", "actions");
  const url = "/predictions/" + p.id;
  if (p.outcome === "pending") {
    actions.append(
      button("✓ Right", "", () => api(url, "PATCH", { outcome: "right" })),
      button("✗ Wrong", "", () => api(url, "PATCH", { outcome: "wrong" })),
    );
  }
  actions.append(button("Delete", "", () => api(url, "DELETE")));
  body.append(actions);

  const node = el("article", "card");
  node.append(poster, body);
  return node;
}

async function refresh() {
  const [predictions, stats] = await Promise.all([api("/predictions"), api("/stats")]);
  renderStats(stats);
  $("list").replaceChildren(
    ...(predictions.length
      ? predictions.map(card)
      : [el("p", "", "No predictions yet. Make your first call above.")]),
  );
}

$("confidence").oninput = (event) => ($("confidence_value").textContent = event.target.value);

$("form").onsubmit = async (event) => {
  event.preventDefault();
  $("save").disabled = true;
  $("message").textContent = "Saving, and asking the AI for a plot twist...";
  try {
    const saved = await api("/predictions", "POST", {
      team: $("team").value,
      prediction: $("prediction").value,
      confidence: Number($("confidence").value),
      check_date: $("check_date").value,
    });
    $("form").reset();
    $("confidence_value").textContent = $("confidence").value;
    $("message").textContent = saved.ai_challenge
      ? "" : "Saved, but the AI challenger did not reply.";
    await refresh();
  } catch (error) {
    showError(error);
  }
  $("save").disabled = false;
};

refresh().catch(showError);
