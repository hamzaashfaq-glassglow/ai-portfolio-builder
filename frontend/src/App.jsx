import { useState } from "react";
import InputForm from "./components/InputForm";
import PortfolioView from "./components/PortfolioView";

export default function App() {
  const [portfolio, setPortfolio] = useState(null);
  const [formData, setFormData] = useState(null);

  function handleGenerated(data, form) {
    setPortfolio(data);
    setFormData(form);
  }

  function handleRegenerate() {
    setPortfolio(null);
  }

  return (
    <div className="min-h-screen">
      {portfolio ? (
        <PortfolioView
          portfolio={portfolio}
          name={formData?.name ?? ""}
          onRegenerate={handleRegenerate}
        />
      ) : (
        <InputForm initialValues={formData} onGenerated={handleGenerated} />
      )}
    </div>
  );
}
