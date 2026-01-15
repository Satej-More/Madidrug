import React, { useState, useEffect } from 'react';
import { Button } from '@/components/ui/button';
import { Copy } from 'lucide-react';
import { toast } from 'sonner';

interface MoleculeViewerProps {
  smiles: string;
  size?: number;
  showCopyButton?: boolean;
}

const MoleculeViewer: React.FC<MoleculeViewerProps> = ({
  smiles,
  size = 300,
  showCopyButton = true
}) => {
  const [imageSrc, setImageSrc] = useState<string>('');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(false);

  useEffect(() => {
    if (!smiles) return;

    setLoading(true);
    setError(false);

    // Using PubChem PUG REST API for reliable image generation
    // Encodes characters like / and \ which are common in SMILES
    const encodedSmiles = encodeURIComponent(smiles);
    const url = `https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/smiles/${encodedSmiles}/PNG?record_type=2d&image_size=${size}x${size}`;

    setImageSrc(url);

    // We can't easily check for 404s with simple img src, but the onLoad/onError handlers will catch it
  }, [smiles, size]);

  const copySmiles = () => {
    navigator.clipboard.writeText(smiles);
    toast.success('SMILES copied to clipboard');
  };

  return (
    <div className="molecule-viewer-container">
      <div className="flex items-start justify-between mb-2">
        <h3 className="text-sm font-medium text-gray-700">Molecular Structure</h3>
        {showCopyButton && (
          <Button
            variant="ghost"
            size="sm"
            className="text-xs"
            onClick={copySmiles}
          >
            <Copy className="w-3 h-3 mr-1" />
            Copy SMILES
          </Button>
        )}
      </div>

      <div
        className="flex items-center justify-center molecule-viewer bg-white bg-opacity-60 rounded-lg p-2 min-h-[200px]"
        style={{ height: `${size}px` }}
      >
        {loading && !error && (
          <div className="absolute animate-pulse text-gray-400">Loading image...</div>
        )}

        {error ? (
          <div className="text-red-500 text-sm p-4 text-center border-2 border-dashed border-red-200 rounded">
            <p>Could not load image.</p>
            <p className="text-xs mt-1 text-gray-400">Invalid SMILES or Service Unavailable</p>
          </div>
        ) : (
          imageSrc && (
            <img
              src={imageSrc}
              alt={`Structure of ${smiles}`}
              style={{ maxWidth: '100%', maxHeight: '100%', display: loading ? 'none' : 'block' }}
              onLoad={() => setLoading(false)}
              onError={() => { setLoading(false); setError(true); }}
            />
          )
        )}
      </div>

      <div className="mt-2 text-xs text-gray-500 overflow-hidden text-ellipsis whitespace-nowrap">
        <span className="font-mono" title={smiles}>{smiles}</span>
      </div>
    </div>
  );
};

export default MoleculeViewer;
