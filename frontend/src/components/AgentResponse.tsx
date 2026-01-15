
import React from 'react';
import { Card, CardContent, CardHeader, CardTitle, CardFooter } from '@/components/ui/card';
import { Brain, MessageSquare, Send } from 'lucide-react';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { useState } from 'react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';

interface AgentResponseProps {
  response: string;
  onAskQuestion: (question: string) => void;
  isLoading?: boolean;
}

const AgentResponse: React.FC<AgentResponseProps> = ({
  response,
  onAskQuestion,
  isLoading = false
}) => {
  const [question, setQuestion] = useState('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (question.trim()) {
      onAskQuestion(question);
      setQuestion('');
    }
  };

  // No longer needed as we use ReactMarkdown

  return (
    <Card className="shadow-lg border-border/50 bg-card/40 backdrop-blur-sm overflow-hidden">
      <CardHeader className="bg-gradient-to-r from-blue-600/20 to-cyan-600/20 border-b border-border/50 text-foreground pb-3">
        <CardTitle className="text-lg flex items-center gap-2">
          <Brain className="h-5 w-5 text-primary" />
          <span className="bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-cyan-400">
            AI Drug Analysis Assistant
          </span>
        </CardTitle>
      </CardHeader>

      <CardContent className="p-4">
        <div className="flex items-start gap-3 mb-4">
          <div className="bg-primary/10 p-2 rounded-full h-fit border border-primary/20">
            <Brain className="h-5 w-5 text-primary" />
          </div>
          <div className="flex-1 p-4 bg-muted/50 rounded-lg rounded-tl-none border border-white/5 overflow-x-auto text-foreground">
            {isLoading ? (
              <div className="animate-pulse space-y-2">
                <div className="h-4 bg-muted rounded w-3/4"></div>
                <div className="h-4 bg-muted rounded w-5/6"></div>
                <div className="h-4 bg-muted rounded w-2/3"></div>
              </div>
            ) : (
              <div className="prose prose-sm max-w-none dark:prose-invert prose-p:text-foreground prose-headings:text-foreground prose-strong:text-foreground prose-code:text-primary">
                <ReactMarkdown remarkPlugins={[remarkGfm]}>
                  {response}
                </ReactMarkdown>
              </div>
            )}
          </div>
        </div>
      </CardContent>

    </Card>
  );
};

export default AgentResponse;
