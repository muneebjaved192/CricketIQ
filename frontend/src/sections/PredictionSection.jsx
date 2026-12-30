import { useState } from "react";
import { CircleAlert, Sparkles, Zap } from "lucide-react";

import { getErrorMessage, predictMatch } from "../api/client";
import FormSelect from "../components/FormSelect";
import SectionHeading from "../components/SectionHeading";
import { SEASONS, VENUES } from "../constants";

const INITIAL_FORM = {
  Team1: "",
  Team2: "",
  Venue: VENUES[0],
  Toss_Winner: "",
  Toss_Decision: "field",
  Season: "2026"
};

const TOSS_DECISIONS = [
  { value: "field", label: "Field" },
  { value: "bat", label: "Bat" }
];

function PredictionResult({ prediction }) {
  return (
    <div className="prediction-result" aria-live="polite">
      <span className="section-tag">Prediction result</span>
      <h2>{prediction.predicted_winner}</h2>
      <p>Predicted winner</p>

      <div className="score-row">
        <div>
          <strong><i className="key team1"></i>{prediction.team1}</strong>
          <span>{prediction.team1_relative_score}%</span>
        </div>

        <div>
          <strong><i className="key team2"></i>{prediction.team2}</strong>
          <span>{prediction.team2_relative_score}%</span>
        </div>
      </div>

      <div className="score-track">
        <div style={{ width: `${prediction.team1_relative_score}%` }}></div>
        <div style={{ width: `${prediction.team2_relative_score}%` }}></div>
      </div>

      <small>{prediction.note}</small>
    </div>
  );
}

function PredictionPlaceholder({ predicting }) {
  return (
    <div className="prediction-placeholder" aria-live="polite">
      <Sparkles size={22} />
      <strong>{predicting ? "Analyzing match..." : "No prediction yet"}</strong>
      <span>Choose both teams and the toss winner, then run the model.</span>
    </div>
  );
}

export default function PredictionSection({ teams }) {
  const [form, setForm] = useState(INITIAL_FORM);
  const [prediction, setPrediction] = useState(null);
  const [predicting, setPredicting] = useState(false);
  const [formError, setFormError] = useState("");

  const handleChange = (event) => {
    const { name, value } = event.target;
    setFormError("");
    setPrediction(null);

    setForm((previous) => {
      const updated = { ...previous, [name]: value };

      if (![updated.Team1, updated.Team2].includes(updated.Toss_Winner)) {
        updated.Toss_Winner = "";
      }

      return updated;
    });
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    setFormError("");

    if (!form.Team1 || !form.Team2 || !form.Toss_Winner) {
      setFormError("Please select both teams and toss winner.");
      return;
    }

    if (form.Team1 === form.Team2) {
      setFormError("Please select two different teams.");
      return;
    }

    try {
      setPredicting(true);
      setPrediction(null);
      setPrediction(await predictMatch(form));
    } catch (error) {
      console.error("Prediction Error:", error);
      setFormError(getErrorMessage(error, "Prediction failed. Please check backend."));
    } finally {
      setPredicting(false);
    }
  };

  const field = (name) => ({ name, value: form[name], onChange: handleChange, disabled: predicting });

  return (
    <section id="prediction" className="section prediction-section">
      <SectionHeading
        tag="Machine learning"
        title="AI Match Predictor"
        description="Predict a match winner using pre-match information."
      />

      <div className="prediction-grid">
        <form className="panel prediction-panel" onSubmit={handleSubmit} noValidate>
          <div className="form-grid">
            <FormSelect label="Team 1" placeholder="Select Team 1" options={teams} {...field("Team1")} />
            <FormSelect label="Team 2" placeholder="Select Team 2" options={teams} {...field("Team2")} />

            <FormSelect
              label="Toss Winner"
              placeholder="Select Toss Winner"
              options={[...new Set([form.Team1, form.Team2].filter(Boolean))]}
              {...field("Toss_Winner")}
            />

            <FormSelect label="Toss Decision" options={TOSS_DECISIONS} {...field("Toss_Decision")} />
            <FormSelect label="Venue" options={VENUES} {...field("Venue")} />
            <FormSelect label="Season" options={SEASONS} {...field("Season")} />
          </div>

          {formError && (
            <p className="form-error" role="alert">
              <CircleAlert size={15} />
              {formError}
            </p>
          )}

          <button className="predict-button" type="submit" disabled={predicting}>
            {predicting ? "Analyzing..." : <><Zap size={18} /> Predict Match Winner</>}
          </button>
        </form>

        {prediction
          ? <PredictionResult prediction={prediction} />
          : <PredictionPlaceholder predicting={predicting} />}
      </div>
    </section>
  );
}
