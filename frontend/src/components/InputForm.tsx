import React, { useState } from 'react';
import { Input } from '@/components/ui/input';
import { Button } from '@/components/ui/button';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { Textarea } from '@/components/ui/textarea';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import {
  BeakerIcon,
  ClipboardCheck,
  Activity,
  Sliders,
  Search
} from 'lucide-react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';

// Updated interfaces for API types
interface AgentAnalysisRequest {
  smiles: string;
  target: string;
  modelType: string;
  question?: string;
}

interface DrugLikeness {
  molecular_weight: number;
  logP: number;
  HBD: number;
  HBA: number;
  drug_likeness: string;
  message: string;
}

interface ADMET {
  absorption: {
    intestinal_absorption: string;
    blood_brain_barrier: string;
    TPSA: number;
    rotatable_bonds: number;
  };
  metabolism: {
    risk_level: string;
    molecular_weight: number;
    logP: number;
  };
  toxicity: {
    risk_level: string;
    hbd: number;
    hba: number;
  };
  message: string;
}

export interface AgentAnalysisResponse {
  drug_smiles: string;
  target_sequence: string;
  drug_likeness: DrugLikeness;
  binding_score: number;
  admet: ADMET;
  message: string;
  ai_analysis?: {
    response: string;
    error?: string;
  };
}

interface InputFormProps {
  onSubmit: (data: {
    smiles: string;
    target?: string;
    modelType?: string;
    numSamples?: number;
    question?: string;
    analysisResult?: AgentAnalysisResponse;
  }) => void;
  formType: 'generator' | 'lipinski' | 'binding' | 'admet' | 'agent';
  isLoading?: boolean;
}

const InputForm: React.FC<InputFormProps> = ({ onSubmit, formType, isLoading = false }) => {
  // Form states
  const [smiles, setSmiles] = useState('');
  const [target, setTarget] = useState('');
  const [modelType, setModelType] = useState('CNN');
  const [numSamples, setNumSamples] = useState(5);
  const [question, setQuestion] = useState('');
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<AgentAnalysisResponse | null>(null);
  const [isProcessing, setIsProcessing] = useState(false);

  // API call function
  const getAgentAnalysis = async (data: AgentAnalysisRequest): Promise<AgentAnalysisResponse> => {
    try {
      const response = await fetch('http://localhost:8001/agent/', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          smiles: data.smiles,
          target: data.target,
          model_type: data.modelType,
          question: data.question
        })
      });

      if (!response.ok) {
        const errorData = await response.json();
        const detail = typeof errorData?.detail === 'object'
          ? JSON.stringify(errorData.detail)
          : (errorData?.detail || 'Analysis failed');
        throw new Error(detail);
      }

      const result = await response.json();
      console.log(result);
      return result;
    } catch (error) {
      console.error('Error in agent analysis:', error);
      throw error;
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setResult(null);
    setIsProcessing(true);
    setError(null);

    try {
      if (formType === 'agent') {
        const analysisResult = await getAgentAnalysis({
          smiles,
          target,
          modelType,
          question: question || undefined
        });

        setResult(analysisResult);

        onSubmit({
          smiles,
          target,
          modelType,
          question,
          analysisResult
        });
      } else {
        onSubmit({
          smiles,
          target,
          modelType,
          numSamples: formType === 'generator' ? numSamples : undefined,
          question: undefined
        });
      }
    } catch (error) {
      console.error('Form submission failed:', error);
      setError(error instanceof Error ? error.message : 'An unexpected error occurred');
    } finally {
      setIsProcessing(false);
    }
  };

  // Example SMILES
  const exampleSmiles = [
    'CC(=O)OC1=CC=CC=C1C(=O)O', // Aspirin
    'CCC1(C(=O)NC(=O)NC1=O)C', // Phenobarbital
    'CC(C)NCC(O)COC1=CC=C(C=C1)CCOC' // Metoprolol
  ];

  const fillExampleSmiles = () => {
    const randomIndex = Math.floor(Math.random() * exampleSmiles.length);
    setSmiles(exampleSmiles[randomIndex]);
  };

  const getFormTitle = () => {
    switch (formType) {
      case 'generator': return 'Molecule Generator';
      case 'lipinski': return 'Lipinski Rule Validator';
      case 'binding': return 'Binding Affinity Predictor';
      case 'admet': return 'ADMET Profiler';
      case 'agent': return 'AI Full Analysis';
      default: return 'Input Form';
    }
  };

  const getFormIcon = () => {
    switch (formType) {
      case 'generator': return <BeakerIcon className="h-5 w-5 text-primary" />;
      case 'lipinski': return <ClipboardCheck className="h-5 w-5 text-primary" />;
      case 'binding': return <Activity className="h-5 w-5 text-primary" />;
      case 'admet': return <Sliders className="h-5 w-5 text-primary" />;
      case 'agent': return <Search className="h-5 w-5 text-primary" />;
      default: return <Search className="h-5 w-5 text-primary" />;
    }
  };

  // Result display component
  const ResultDisplay = ({ result }: { result: AgentAnalysisResponse }) => (
    <div className="mt-6 space-y-4">
      <div className="border border-border/50 rounded-lg p-6 bg-card/50 backdrop-blur-sm shadow-sm">
        <h3 className="text-xl font-semibold mb-6 flex items-center gap-2">
          <span className="bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-cyan-400">
            Analysis Results
          </span>
        </h3>

        {/* Drug Likeness Section */}
        <div className="mb-6">
          <h4 className="text-lg font-medium mb-3 text-primary flex items-center gap-2">
            <ClipboardCheck className="h-5 w-5" />
            Lipinski's Rule Analysis
          </h4>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="bg-muted/30 p-4 rounded-lg border border-white/5">
              <div className="font-medium mb-2 text-foreground">Parameters</div>
              <ul className="space-y-2 text-sm text-muted-foreground">
                <li className="flex justify-between">
                  <span>Molecular Weight:</span>
                  <span className="text-foreground">{(result.drug_likeness.molecular_weight || 0).toFixed(2)} g/mol</span>
                </li>
                <li className="flex justify-between">
                  <span>LogP:</span>
                  <span className="text-foreground">{(result.drug_likeness.logP || 0).toFixed(2)}</span>
                </li>
                <li className="flex justify-between">
                  <span>H-Bond Donors:</span>
                  <span className="text-foreground">{result.drug_likeness.HBD}</span>
                </li>
                <li className="flex justify-between">
                  <span>H-Bond Acceptors:</span>
                  <span className="text-foreground">{result.drug_likeness.HBA}</span>
                </li>
              </ul>
            </div>
            <div className="bg-muted/30 p-4 rounded-lg border border-white/5">
              <div className="font-medium mb-2 text-foreground">Limits</div>
              <ul className="space-y-2 text-sm text-muted-foreground">
                <li>MW ≤ 500 g/mol</li>
                <li>LogP ≤ 5</li>
                <li>HBD ≤ 5</li>
                <li>HBA ≤ 10</li>
              </ul>
            </div>
          </div>
          <div className="mt-3 text-sm font-medium text-green-400">
            Status: {result.drug_likeness.drug_likeness}
          </div>
        </div>

        {/* Binding Affinity Section */}
        <div className="mb-6">
          <h4 className="text-lg font-medium mb-3 text-primary flex items-center gap-2">
            <Activity className="h-5 w-5" />
            Binding Affinity Analysis
          </h4>
          <div className="bg-muted/30 p-4 rounded-lg border border-white/5">
            <ul className="space-y-2 text-sm">
              <li className="flex justify-between text-muted-foreground">
                <span>Binding Score:</span>
                <span className="font-medium text-foreground">{(result.binding_score || 0).toFixed(3)}</span>
              </li>
              <li className="text-muted-foreground text-sm mt-2">
                {result.message}
              </li>
            </ul>
          </div>
        </div>

        {/* ADMET Properties Section */}
        <div className="mb-6">
          <h4 className="text-lg font-medium mb-3 text-primary flex items-center gap-2">
            <Sliders className="h-5 w-5" />
            ADMET Properties
          </h4>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            {/* Absorption */}
            <div className="bg-muted/30 p-4 rounded-lg border border-white/5">
              <h5 className="font-medium mb-2 text-foreground">Absorption</h5>
              <ul className="space-y-2 text-sm text-muted-foreground">
                <li className="flex justify-between">
                  <span>Intestinal:</span>
                  <span className="text-foreground">{result.admet.absorption.intestinal_absorption}</span>
                </li>
                <li className="flex justify-between">
                  <span>Blood-Brain Barrier:</span>
                  <span className="text-foreground">{result.admet.absorption.blood_brain_barrier}</span>
                </li>
                <li className="flex justify-between">
                  <span>TPSA:</span>
                  <span className="text-foreground">{result.admet.absorption.TPSA}</span>
                </li>
                <li className="flex justify-between">
                  <span>Rotatable Bonds:</span>
                  <span className="text-foreground">{result.admet.absorption.rotatable_bonds}</span>
                </li>
              </ul>
            </div>

            {/* Metabolism */}
            <div className="bg-muted/30 p-4 rounded-lg border border-white/5">
              <h5 className="font-medium mb-2 text-foreground">Metabolism</h5>
              <ul className="space-y-2 text-sm text-muted-foreground">
                <li className="flex justify-between">
                  <span>Risk Level:</span>
                  <span className={`font-medium ${result.admet.metabolism.risk_level === 'Low'
                    ? 'text-green-400'
                    : 'text-red-400'
                    }`}>
                    {result.admet.metabolism.risk_level}
                  </span>
                </li>
                <li className="flex justify-between">
                  <span>Molecular Weight:</span>
                  <span className="text-foreground">{(result.admet.metabolism.molecular_weight || 0).toFixed(2)}</span>
                </li>
                <li className="flex justify-between">
                  <span>LogP:</span>
                  <span className="text-foreground">{(result.admet.metabolism.logP || 0).toFixed(2)}</span>
                </li>
              </ul>
            </div>

            {/* Toxicity */}
            <div className="bg-muted/30 p-4 rounded-lg border border-white/5">
              <h5 className="font-medium mb-2 text-foreground">Toxicity</h5>
              <ul className="space-y-2 text-sm text-muted-foreground">
                <li className="flex justify-between">
                  <span>Risk Level:</span>
                  <span className={`font-medium ${result.admet.toxicity.risk_level === 'Low'
                    ? 'text-green-400'
                    : 'text-red-400'
                    }`}>
                    {result.admet.toxicity.risk_level}
                  </span>
                </li>
                <li className="flex justify-between">
                  <span>HBD:</span>
                  <span className="text-foreground">{result.admet.toxicity.hbd}</span>
                </li>
                <li className="flex justify-between">
                  <span>HBA:</span>
                  <span className="text-foreground">{result.admet.toxicity.hba}</span>
                </li>
              </ul>
            </div>
          </div>
        </div>

        {/* AI Analysis Section */}
        {result.ai_analysis && (
          <div className="mt-6">
            <h4 className="text-lg font-medium mb-3 text-primary flex items-center gap-2">
              <Search className="h-5 w-5" />
              AI Analysis
            </h4>
            <div className="bg-muted/30 p-4 rounded-lg overflow-x-auto border border-white/5">
              {result.ai_analysis.error ? (
                <div className="text-red-400 text-sm">{result.ai_analysis.error}</div>
              ) : (
                <div className="prose prose-sm max-w-none dark:prose-invert markdown-container prose-p:text-muted-foreground prose-headings:text-foreground prose-strong:text-foreground">
                  <ReactMarkdown remarkPlugins={[remarkGfm]}>
                    {typeof result.ai_analysis.response === 'string'
                      ? result.ai_analysis.response
                      : JSON.stringify(result.ai_analysis.response, null, 2)}
                  </ReactMarkdown>
                </div>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );

  return (
    <div className="space-y-6">
      <Card className="w-full shadow-lg border-border/50 bg-card/40 backdrop-blur-sm">
        <CardHeader className="pb-3 border-b border-border/50">
          <CardTitle className="text-lg flex items-center gap-2 text-foreground">
            {getFormIcon()}
            {getFormTitle()}
          </CardTitle>
        </CardHeader>
        <CardContent className="pt-6">
          <form onSubmit={handleSubmit} className="space-y-4">
            {formType === 'generator' && (
              <div className="space-y-2">
                <label htmlFor="numSamples" className="text-sm font-medium text-foreground">
                  Number of Molecules to Generate
                </label>
                <div className="flex gap-3">
                  <Input
                    id="numSamples"
                    type="number"
                    min={1}
                    max={10}
                    value={numSamples}
                    onChange={(e) => setNumSamples(parseInt(e.target.value))}
                    className="w-full bg-background/50 border-input font-mono"
                  />
                </div>
              </div>
            )}

            <div className="space-y-2">
              <div className="flex justify-between">
                <label htmlFor="smiles" className="text-sm font-medium text-foreground">
                  {formType === 'generator' ? 'Seed SMILES (Optional)' : 'SMILES String'}
                </label>
                <Button
                  type="button"
                  variant="ghost"
                  size="sm"
                  className="text-xs h-5 px-2 text-primary hover:text-primary/80"
                  onClick={fillExampleSmiles}
                >
                  Use Example
                </Button>
              </div>
              <Textarea
                id="smiles"
                placeholder="Enter SMILES notation, e.g., CC(=O)OC1=CC=CC=C1C(=O)O for Aspirin"
                value={smiles}
                onChange={(e) => setSmiles(e.target.value)}
                className="font-mono text-sm bg-background/50 border-input"
                required={formType !== 'generator'}
              />
            </div>

            {(formType === 'binding' || formType === 'agent') && (
              <div className="space-y-2">
                <label htmlFor="target" className="text-sm font-medium text-foreground">Target Protein</label>
                <Input
                  id="target"
                  placeholder="e.g., 5HT2A, EGFR"
                  value={target}
                  onChange={(e) => setTarget(e.target.value)}
                  className="bg-background/50 border-input"
                  required
                />
              </div>
            )}

            {(formType === 'binding' || formType === 'agent') && (
              <div className="space-y-2">
                <label htmlFor="modelType" className="text-sm font-medium text-foreground">Model Type</label>
                <Select value={modelType} onValueChange={setModelType}>
                  <SelectTrigger id="modelType" className="bg-background/50">
                    <SelectValue placeholder="Select model" />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="CNN">CNN</SelectItem>
                    <SelectItem value="GNN">GNN</SelectItem>
                    <SelectItem value="Transformer">Transformer</SelectItem>
                  </SelectContent>
                </Select>
              </div>
            )}

            {formType === 'agent' && (
              <div className="space-y-2">
                <label htmlFor="question" className="text-sm font-medium text-foreground">
                  Question (Optional)
                </label>
                <Textarea
                  id="question"
                  placeholder="e.g., Is this molecule suitable for diabetic patients?"
                  value={question}
                  onChange={(e) => setQuestion(e.target.value)}
                  className="bg-background/50 border-input"
                />
              </div>
            )}

            {error && (
              <div className="text-red-400 text-sm p-3 bg-red-500/10 border border-red-500/20 rounded-md">
                {error}
              </div>
            )}

            <Button
              type="submit"
              className="w-full bg-primary hover:bg-primary/90 text-primary-foreground shadow-lg shadow-blue-500/20 transition-all hover:shadow-blue-500/40"
              disabled={isLoading || isProcessing}
            >
              {isLoading || isProcessing ? 'Processing...' : 'Submit'}
            </Button>
          </form>
        </CardContent>
      </Card>

      {/* Display results if available */}
      {result && <ResultDisplay result={result} />}
    </div>
  );
};

export default InputForm;