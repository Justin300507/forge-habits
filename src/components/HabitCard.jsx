import { CheckSquare, Calendar } from 'lucide-react';
const HabitCard = ({ habit }) => {
  return (
    <div className="bg-white dark:bg-slate-800 rounded-xl border border-slate-100 dark:border-slate-700 p-4 flex items-center justify-between hover:shadow-sm transition-shadow">
      <div className="flex items-center gap-3">
        <div className="w-9 h-9 rounded-lg bg-indigo-50 dark:bg-indigo-900/30 flex items-center justify-center">
          <CheckSquare className="text-indigo-600" size={18} />
        </div>
        <div>
          <p className="text-sm font-semibold text-slate-900 dark:text-white">{habit.name}</p>
          <p className="text-xs text-slate-500 dark:text-slate-400">Streak: {habit.current_streak}</p>
        </div>
      </div>
      <button className="bg-indigo-600 hover:bg-indigo-700 text-white px-3 py-1 rounded flex items-center gap-1.5">
        <Calendar size={14} /> Complete
      </button>
    </div>
  );
};
export default HabitCard;