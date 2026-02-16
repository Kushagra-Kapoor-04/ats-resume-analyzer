import { useState, useEffect } from 'react';

/**
 * Reusable ScoreCard component for displaying a single metric.
 * Animates from 0 to the target score on mount.
 */
export default function ScoreCard({ title, score, icon, delay = 0 }) {
    const [displayScore, setDisplayScore] = useState(0);

    // Animate counter from 0 → score
    useEffect(() => {
        const clampedScore = Math.min(Math.max(Math.round(score), 0), 100);
        let current = 0;
        const step = Math.max(1, Math.floor(clampedScore / 40));
        const timer = setTimeout(() => {
            const interval = setInterval(() => {
                current += step;
                if (current >= clampedScore) {
                    current = clampedScore;
                    clearInterval(interval);
                }
                setDisplayScore(current);
            }, 20);
            return () => clearInterval(interval);
        }, delay);
        return () => clearTimeout(timer);
    }, [score, delay]);

    // Colour based on value
    const getColor = (val) => {
        if (val >= 75) return { text: 'text-emerald-400', ring: 'ring-emerald-500/30', bg: 'bg-emerald-500/15', label: 'Excellent' };
        if (val >= 50) return { text: 'text-amber-400', ring: 'ring-amber-500/30', bg: 'bg-amber-500/15', label: 'Good' };
        return { text: 'text-rose-400', ring: 'ring-rose-500/30', bg: 'bg-rose-500/15', label: 'Needs Work' };
    };

    const color = getColor(displayScore);

    return (
        <div
            className="glass-card-hover p-6 flex flex-col items-center gap-3 animate-fade-in-up"
            style={{ animationDelay: `${delay}ms` }}
        >
            {/* Icon */}
            {icon && <span className={`text-2xl ${color.text}`}>{icon}</span>}

            {/* Title */}
            <h3 className="text-xs font-semibold uppercase tracking-widest text-slate-400">{title}</h3>

            {/* Score */}
            <p className={`text-5xl font-extrabold tabular-nums ${color.text}`}>
                {displayScore}<span className="text-2xl">%</span>
            </p>

            {/* Badge */}
            <span className={`text-[10px] font-bold uppercase tracking-wider px-3 py-1 rounded-full ring-1 ${color.ring} ${color.bg} ${color.text}`}>
                {color.label}
            </span>
        </div>
    );
}
