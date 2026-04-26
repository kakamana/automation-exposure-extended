"use client";

import { useState } from "react";

const API = process.env.NEXT_PUBLIC_API ?? "http://localhost:8000";

type Path = { occupation: string; skill_similarity: number; composite: number };
type Exposure = {
  occupation: string;
  automation_score: number;
  llm_exposure: number;
  composite: number;
  total_risk: number;
  high_risk: boolean;
  alpha_used: number;
  transition_paths: Path[];
  disclaimer: string;
};

const EXAMPLES = [
  "Bookkeeper", "Software Engineer", "Truck Driver",
  "Graphic Designer", "Registered Nurse", "Customs Officer",
  "Project Manager",
];

export default function Home() {
  const [occupation, setOccupation] = useState("Bookkeeper");
  const [data, setData] = useState<Exposure | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function run() {
    setLoading(true);
    setError(null);
    try {
      const res = await fetch(`${API}/exposure`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ occupation }),
      });
      if (!res.ok) {
        setError(`API ${res.status}`);
        setData(null);
      } else {
        setData(await res.json());
      }
    } catch (e: unknown) {
      const msg = e instanceof Error ? e.message : "request failed";
      setError(msg);
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="min-h-screen p-8 max-w-3xl mx-auto">
      <h1 className="text-3xl font-bold">Automation Exposure</h1>
      <p className="opacity-70 mb-6">
        Frey-Osborne (2017) + Felten (2023) + Eloundou (2023) — stacked.
      </p>

      <div className="flex flex-wrap gap-3 mb-4 items-end">
        <label className="flex flex-col text-sm">
          <span className="opacity-70">Occupation</span>
          <input
            value={occupation}
            onChange={(e) => setOccupation(e.target.value)}
            className="border rounded-lg px-2 py-1 w-72"
          />
        </label>
        <button
          onClick={run}
          disabled={loading}
          className="rounded-xl px-4 py-2 bg-black text-white disabled:opacity-50"
        >
          {loading ? "Scoring..." : "Score"}
        </button>
      </div>
      <div className="flex flex-wrap gap-2 mb-6">
        {EXAMPLES.map((e) => (
          <button
            key={e}
            onClick={() => setOccupation(e)}
            className="text-xs rounded-full px-3 py-1 bg-gray-100 hover:bg-gray-200"
          >
            {e}
          </button>
        ))}
      </div>

      {error && <div className="text-rose-600 text-sm mb-3">{error}</div>}

      {data && (
        <>
          <div className="grid grid-cols-2 gap-3">
            <Stat label="Frey-Osborne" value={data.automation_score.toFixed(2)} />
            <Stat label="LLM-era exposure" value={data.llm_exposure.toFixed(2)} />
            <Stat label="Composite" value={data.composite.toFixed(2)} />
            <Stat label="Risk probability" value={(data.total_risk * 100).toFixed(0) + "%"} />
          </div>
          <div className="mt-6 rounded-2xl border p-4">
            <div className="text-xs uppercase opacity-60">Transition pathways</div>
            <ul className="mt-2 space-y-1 text-sm">
              {data.transition_paths.map((p) => (
                <li key={p.occupation} className="flex justify-between">
                  <span>{p.occupation}</span>
                  <span className="font-mono opacity-70">
                    sim {p.skill_similarity.toFixed(2)} · composite {p.composite.toFixed(2)}
                  </span>
                </li>
              ))}
            </ul>
          </div>
          <p className="mt-6 text-xs opacity-60 italic">{data.disclaimer}</p>
        </>
      )}
    </main>
  );
}

function Stat({ label, value }: { label: string; value: string }) {
  return (
    <div className="rounded-2xl border p-4">
      <div className="text-xs uppercase tracking-wide opacity-60">{label}</div>
      <div className="text-2xl font-semibold mt-1">{value}</div>
    </div>
  );
}
