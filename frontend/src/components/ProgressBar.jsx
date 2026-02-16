import { useState, useEffect } from 'react';

/**
 * Animated progress bar for section scores.
 */
export default function ProgressBar({ label, percentage, delay = 0 }) {
    const [width, setWidth] = useState(0);
    const clamped = Math.min(Math.max(Math.round(percentage), 0), 100);

    useEffect(() => {
        const timer = setTimeout(() => setWidth(clamped), delay);
        return () => clearTimeout(timer);
    }, [clamped, delay]);

    const barColor =
        clamped >= 75 ? 'bg-emerald-500' :
            clamped >= 50 ? 'bg-amber-500' :
                'bg-rose-500';

    return (
        <div className="mb-5">
            <div className="flex justify-between items-center mb-1.5">
                <span className="text-sm font-medium text-slate-300 capitalize">{label}</span>
                <span className="text-sm font-bold text-slate-400 tabular-nums">{clamped}%</span>
            </div>
            <div className="w-full h-2 bg-slate-700/60 rounded-full overflow-hidden">
                <div
                    className={`h-full rounded-full transition-all duration-1000 ease-out ${barColor}`}
                    style={{ width: `${width}%` }}
                />
            </div>
        </div>
    );
}
