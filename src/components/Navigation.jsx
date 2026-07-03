import { NavLink } from 'react-router-dom';
import { LayoutDashboard, ListTodo, Zap, Users, Settings } from 'lucide-react';
const Navigation = () => {
  const navClass = ({ isActive }) =>
    isActive
      ? 'flex items-center gap-2.5 px-3 py-2 rounded-lg text-sm font-medium bg-indigo-600 text-white'
      : 'flex items-center gap-2.5 px-3 py-2 rounded-lg text-sm font-medium text-slate-400 hover:bg-slate-800 hover:text-white';
  return (
    <aside className="w-56 bg-slate-900 text-slate-200 flex flex-col px-3 py-4 fixed h-full">
      <div className="flex items-center gap-2 px-2 mb-6">
        <div className="w-7 h-7 rounded-lg bg-gradient-to-br from-indigo-500 to-violet-500 flex items-center justify-center">
          <span className="text-white text-sm font-bold">A</span>
        </div>
        <span className="font-bold text-white text-sm">HabitApp</span>
      </div>
      <nav className="flex-1 space-y-0.5">
        <NavLink to="/dashboard" className={navClass}>
          <LayoutDashboard size={16} /> Dashboard
        </NavLink>
        <NavLink to="/habits" className={navClass}>
          <ListTodo size={16} /> Habits
        </NavLink>
        <NavLink to="/report" className={navClass}>
          <Zap size={16} /> Weekly Report
        </NavLink>
        <NavLink to="/profile" className={navClass}>
          <Users size={16} /> Profile
        </NavLink>
        <NavLink to="/settings" className={navClass}>
          <Settings size={16} /> Settings
        </NavLink>
      </nav>
    </aside>
  );
};
export default Navigation;