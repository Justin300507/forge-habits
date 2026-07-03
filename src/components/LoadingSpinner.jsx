import { Clock } from 'lucide-react';
const LoadingSpinner = () => (
  <div className="flex items-center justify-center py-4">
    <Clock className="animate-spin text-indigo-600" size={24} />
  </div>
);
export default LoadingSpinner;