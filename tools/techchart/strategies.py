"""Strategy cards: four rule-based NSE swing setups, checked on the board's own daily prices.

The rules are the swing (daily and weekly) example cards from India Swing Trader
(github.com/niftytrader36/india-swing-trader, MIT License), rewritten here as plain Python.
None of that project's code or binaries is used.

  momentum   Momentum funnel: RSI(14) crosses above 60 in a rising trend, RS rank 70+, Nifty not weak
  pullback   Pullback to a rising 20 EMA, then a green close above the prior high
  high52     52-week high breakout on 1.5x volume, weekly chart above a rising 30-week average
  weekly26   Weekly close at a 26-week high above a rising 30-week average (weekly chart)

For each card it gives today's signals (with entry, stop and target from the card's own
formulas), trades still open by the card's rules, and a backtest over the ~2 years of prices
the board already downloads, after about 0.25% round-trip charges.

Every number comes from the downloaded bars. Nothing is estimated or invented; a stock with
too little history is skipped. Information only: this never places, changes or cancels an order.
"""
import datetime as dt
import math

import numpy as np
import pandas as pd

COST_PCT = 0.25    # round-trip delivery charges (STT, exchange, stamp, GST), approximate; tax not included
TICK = 0.05

CARDS = [
    {"key": "momentum", "title": "Momentum funnel", "tf": "Daily",
     "desc": "Strong stock in a rising market: RSI(14) crosses above 60 while the trend is up.",
     "rules": ["Nifty 50 not weak (close above its 50-day EMA, or above the 200-day average)",
               "Relative strength rank 70+ (6-month return vs the other board stocks)",
               "Close above the 200-day, 50-day above 200-day, close above the 50-day",
               "RSI(14) crosses above 60 today, on above-average volume (50-day)",
               "Buy stop 0.1% above today's high, valid 2 days",
               "Stop: the higher of the 10-day low −0.5% and entry − 3 ATR · Target 2R · Out after 20 days"]},
    {"key": "pullback", "title": "EMA pullback", "tf": "Daily",
     "desc": "Uptrend stock dips to its rising 20 EMA, then closes green above the prior day's high.",
     "rules": ["Close above the 50-day, and the 50-day above the 200-day",
               "20 EMA rising over 5 days; a low touched the 20 EMA (within 0.5%) in the last 3 days",
               "Green day that closes above the previous day's high",
               "₹20 crore+ average daily turnover",
               "Buy stop ₹0.05 above today's high, valid 2 days",
               "Stop: the lower of the 5-day low and entry − 1 ATR · No fixed target: out on a close under the 20 EMA or after 25 days"]},
    {"key": "high52", "title": "52-week high breakout", "tf": "Daily + weekly",
     "desc": "Close at a new 52-week high on 1.5x volume, while the weekly chart is in an uptrend.",
     "rules": ["Weekly close above a rising 30-week average",
               "Close above the highest high of the last 250 days",
               "Volume 1.5x the 50-day average; close in the top 40% of the day's range",
               "₹5 crore+ average daily turnover",
               "Buy at the next open",
               "Stop: entry − 2 ATR, then trails at the highest close − 3 ATR · Out after 60 days"]},
    {"key": "weekly26", "title": "Weekly 26-week breakout", "tf": "Weekly",
     "desc": "Weekly close at a 26-week high above a rising 30-week average. Slow, trend-following.",
     "rules": ["Nifty 50 not weak (half size when it is only neutral)",
               "Close above the 200-day average, price ₹50+, ₹10 crore+ average daily turnover",
               "Weekly close above the highest weekly close of the last 26 weeks",
               "Above a 30-week average that is rising over 4 weeks",
               "Buy at the next week's open (checked on finished weeks only)",
               "Stop: entry − 2 weekly ATR · Out on a weekly close under the 30-week average, or after 104 weeks"]},
]


def tick(v, up=False):
    if v is None or not math.isfinite(v):
        return None
    f = math.ceil if up else math.floor
    return round(f(round(v / TICK, 6)) * TICK, 2)


def frame(b):
    """Board bars (bars/<SYM>.json) to a daily OHLCV frame."""
    df = pd.DataFrame({"Open": b["o"], "High": b["h"], "Low": b["l"], "Close": b["c"], "Volume": b["v"]},
                      index=pd.to_datetime(b["d"]), dtype=float)
    df = df.dropna(subset=["Open", "High", "Low", "Close"])
    # Yahoo pads some days with flat zero-volume candles; they are not real sessions.
    flat = (df["Open"] == df["High"]) & (df["High"] == df["Low"]) & (df["Low"] == df["Close"]) & (df["Volume"] <= 0)
    return df[~flat]


def weekly(df):
    w = df.resample("W-FRI").agg({"Open": "first", "High": "max", "Low": "min", "Close": "last", "Volume": "sum"})
    w = w.dropna(subset=["Close"])
    last_day = df.index[-1]
    w.index = [min(ix, last_day) if ix >= last_day else ix for ix in w.index]  # label = last real day of the week
    return w


def rsi(c, n=14):
    d = c.diff()
    up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return 100 - 100 / (1 + up / dn.replace(0, np.nan))


def atr(df, n=14):
    pc = df["Close"].shift()
    tr = pd.concat([df["High"] - df["Low"], (df["High"] - pc).abs(), (df["Low"] - pc).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / n, adjust=False).mean()


def market_regime(nf):
    """Nifty 50 per day: bullish (close above its 50-day EMA), bearish (below the 50 EMA and the 200-day
    average), otherwise neutral."""
    if nf is None or len(nf) < 60:
        return None
    c = nf["Close"].astype(float)
    c.index = pd.to_datetime([ix.date() for ix in c.index])
    e50, s200 = c.ewm(span=50, adjust=False).mean(), c.rolling(200, min_periods=120).mean()
    reg = pd.Series("neutral", index=c.index)
    reg[c > e50] = "bullish"
    reg[(c < e50) & (c < s200)] = "bearish"
    return reg


def prepare(df):
    c, v = df["Close"], df["Volume"]
    x = df.copy()
    x["sma50"], x["sma200"] = c.rolling(50).mean(), c.rolling(200).mean()
    x["ema20"] = c.ewm(span=20, adjust=False).mean()
    x["rsi"], x["atr"] = rsi(c), atr(df)
    x["avgvol50"] = v.rolling(50).mean()
    x["value_cr"] = (c * v).rolling(20).mean() / 1e7
    return x


# ---- each card: signal series + how to enter, stop, target and exit -------------------------------------

def sig_momentum(x, ctx):
    r = x["rsi"]
    rs = ctx["rs"]
    reg = ctx["regime"]
    ok_mkt = reg.reindex(x.index).ffill().ne("bearish") if reg is not None else pd.Series(True, index=x.index)
    return ((r > 60) & (r.shift() <= 60) & (x["Close"] > x["sma50"]) & (x["sma50"] > x["sma200"])
            & (x["Close"] > x["sma200"]) & (x["Volume"] > x["avgvol50"]) & (rs.reindex(x.index) >= 70) & ok_mkt)


def sig_pullback(x, ctx):
    e = x["ema20"]
    touched = (x["Low"] <= e * 1.005).rolling(3).max().astype(bool)
    return ((x["Close"] > x["sma50"]) & (x["sma50"] > x["sma200"]) & (e > e.shift(5)) & touched
            & (x["Close"] > x["Open"]) & (x["Close"] > x["High"].shift()) & (x["value_cr"] >= 20))


def sig_high52(x, ctx):
    w = ctx["weekly"]
    s30 = w["Close"].rolling(30).mean()
    wk_ok = ((w["Close"] > s30) & (s30 > s30.shift(4))).shift(1)  # last finished week, so no look-ahead
    wk_ok = wk_ok.reindex(x.index, method="ffill").fillna(False).astype(bool)
    rng = (x["High"] - x["Low"]).replace(0, np.nan)
    return ((x["Close"] > x["High"].rolling(250).max().shift()) & (x["Volume"] > 1.5 * x["avgvol50"])
            & ((x["Close"] - x["Low"]) / rng > 0.6) & (x["value_cr"] >= 5) & wk_ok)


def sig_weekly26(w, ctx):
    d = ctx["daily"]
    s30 = w["Close"].rolling(30).mean()
    dd = d[["Close", "sma200", "value_cr"]].reindex(w.index, method="ffill")
    reg = ctx["regime"]
    ok_mkt = (reg.reindex(w.index, method="ffill").ne("bearish") if reg is not None else pd.Series(True, index=w.index))
    return ((w["Close"] > w["Close"].rolling(26).max().shift()) & (w["Close"] > s30) & (s30 > s30.shift(4))
            & (dd["Close"] > dd["sma200"]) & (dd["Close"] >= 50) & (dd["value_cr"] >= 10) & ok_mkt)


def plan(key, x, i, entry):
    """Initial stop and target for an entry at bar i's levels (the card's formulas, rounded to the NSE tick)."""
    a = float(x["atr"].iloc[i])
    if key == "momentum":
        stop = max(float(x["Low"].iloc[max(0, i - 9):i + 1].min()) * 0.995, entry - 3 * a)
    elif key == "pullback":
        stop = min(float(x["Low"].iloc[max(0, i - 4):i + 1].min()), entry - a) - 0.05
    else:  # high52, weekly26
        stop = entry - 2 * a
    stop = tick(stop)
    target = tick(entry + 2 * (entry - stop), up=True) if key == "momentum" else None
    return stop, target


def trigger(key, x, i):
    """Buy-stop price for a signal on bar i, or None for a buy at the next open."""
    h = float(x["High"].iloc[i])
    if key == "momentum":
        return tick(h * 1.001, up=True)
    if key == "pullback":
        return tick(h + 0.05, up=True)
    return None


VALID = {"momentum": 2, "pullback": 2}
TIME_BARS = {"momentum": 20, "pullback": 25, "high52": 60, "weekly26": 104}


def simulate(key, x, sig):
    """Walk the bars once: every trade the card would have taken (one at a time per stock)."""
    o, h, l, c = (x[k].to_numpy(float) for k in ("Open", "High", "Low", "Close"))
    a = x["atr"].to_numpy(float)
    s = sig.fillna(False).to_numpy(bool)
    n = len(x)
    ema20 = x["ema20"].to_numpy(float) if key == "pullback" else None
    s30 = x["Close"].rolling(30).mean().to_numpy(float) if key == "weekly26" else None
    trades, i = [], 0
    while i < n - 1:
        if not s[i]:
            i += 1
            continue
        trig = trigger(key, x, i)
        j, entry = None, None
        if trig is None:
            j, entry = i + 1, o[i + 1]
        else:
            for k in range(i + 1, min(n, i + 1 + VALID[key])):
                if h[k] >= trig:
                    j, entry = k, max(o[k], trig)
                    break
        if j is None:
            i += 1
            continue
        stop0, target = plan(key, x, i, entry)
        if stop0 is None or stop0 >= entry:
            i += 1
            continue
        if key == "momentum":
            target = tick(entry + 2 * (entry - stop0), up=True)
        stop, exit_px, exit_i, why = stop0, None, None, None
        for k in range(j, n):
            if l[k] <= stop:  # inside a bar the stop is assumed to come before the target
                exit_px, why = (min(o[k], stop) if k > j else stop), "stop"
            elif target and h[k] >= target:
                exit_px, why = (max(o[k], target) if k > j else target), "target"
            elif key == "pullback" and c[k] < ema20[k]:
                exit_px, why = c[k], "rule"
            elif key == "weekly26" and c[k] < s30[k]:
                exit_px, why = c[k], "rule"
            elif k - j + 1 >= TIME_BARS[key]:
                exit_px, why = c[k], "time"
            if exit_px is not None:
                exit_i = k
                break
            if key == "high52":
                stop = max(stop, tick(float(np.max(c[j:k + 1])) - 3 * a[k]))
        risk = entry - stop0
        t = {"i": i, "j": j, "entry": round(float(entry), 2), "stop0": stop0, "target": target, "stop": stop}
        if exit_i is None:
            t.update(open=True, last=round(float(c[-1]), 2))
            trades.append(t)
            break
        net = (exit_px / entry - 1) * 100 - COST_PCT
        t.update(open=False, exit=round(float(exit_px), 2), why=why, k=exit_i, pct=round(net, 2),
                 r=round((exit_px - entry - entry * COST_PCT / 100) / risk, 2))
        trades.append(t)
        i = exit_i + 1
    return trades


def _date(x, i):
    return x.index[i].date().isoformat()


def run(bars_by_sym, nf=None, names=None, now=None, live=False):
    """bars_by_sym: {SYM: bars dict}. Returns the data for the Strategies tab."""
    names = names or {}
    regime = market_regime(nf)
    daily, notes = {}, []
    for sym, b in bars_by_sym.items():
        try:
            df = frame(b)
            if len(df) >= 260:
                daily[sym] = prepare(df)
        except Exception as e:  # one bad file must not stop the rest
            notes.append(f"{sym}: {type(e).__name__}")
    if not daily:
        return {"cards": [], "notes": ["No price history to check the strategies on."]}
    closes = pd.DataFrame({s: x["Close"] for s, x in daily.items()})
    rs = (closes / closes.shift(126) - 1).rank(axis=1, pct=True) * 100

    today = (now.date() if now else dt.date.today())
    last_week_done = None
    out_cards = []
    for card in CARDS:
        key = card["key"]
        signals, open_trades, closed = [], [], []
        for sym, x in daily.items():
            ctx = {"rs": rs[sym], "regime": regime}
            if key == "weekly26":
                w = weekly(x[["Open", "High", "Low", "Close", "Volume"]])
                # The last week is finished only once its Friday session is in (after 3:30 PM IST on Friday).
                lw = w.index[-1].date()
                done = lw.weekday() == 4 and (lw < today or not live)
                if not done:
                    w = w.iloc[:-1]
                last_week_done = w.index[-1].date().isoformat() if len(w) else last_week_done
                if len(w) < 40:
                    continue
                w = w.assign(atr=atr(w), ema20=np.nan)
                ctx["daily"] = x
                sig = sig_weekly26(w, ctx)
                bx = w
            else:
                if key == "high52":
                    ctx["weekly"] = weekly(x[["Open", "High", "Low", "Close", "Volume"]])
                sig = {"momentum": sig_momentum, "pullback": sig_pullback, "high52": sig_high52}[key](x, ctx)
                bx = x
            trades = simulate(key, bx, sig)
            nm = names.get(sym) or sym
            for t in trades:
                if t["open"]:
                    open_trades.append({"symbol": sym, "name": nm, "since": _date(bx, t["j"]), "entry": t["entry"],
                                        "stop": t["stop"], "target": t["target"], "last": t["last"],
                                        "pct": round((t["last"] / t["entry"] - 1) * 100, 2)})
                else:
                    closed.append({"symbol": sym, "in": _date(bx, t["j"]), "out": _date(bx, t["k"]), "pct": t["pct"],
                                   "r": t["r"], "why": t["why"]})
            # Today's signal (or one still inside its 2-day buy-stop window that hasn't triggered yet).
            sarr = sig.fillna(False).to_numpy(bool)
            n = len(bx)
            for back in range(0, VALID.get(key, 1)):
                i = n - 1 - back
                if i < 0 or not sarr[i]:
                    continue
                trig = trigger(key, bx, i)
                if trig is not None and back and float(bx["High"].iloc[i + 1:].max()) >= trig:
                    break  # already triggered: it shows as an open trade
                entry = trig if trig is not None else float(bx["Close"].iloc[-1])
                stop, target = plan(key, bx, i, entry)
                if stop is None or stop >= entry:
                    break
                row = {"symbol": sym, "name": nm, "date": _date(bx, i), "close": round(float(bx["Close"].iloc[-1]), 2),
                       "order": "buy_stop" if trig is not None else "next_open", "entry": round(entry, 2),
                       "stop": stop, "target": target, "risk_pct": round((entry - stop) / entry * 100, 2),
                       "rs": None if pd.isna(rs[sym].iloc[-1]) else round(float(rs[sym].iloc[-1])),
                       "rsi": round(float(x["rsi"].iloc[-1]), 1),
                       "vol_x": round(float(x["Volume"].iloc[-1] / max(1.0, x["avgvol50"].iloc[-1])), 2)}
                if key == "weekly26" and regime is not None:
                    row["half_size"] = regime.iloc[-1] == "neutral"
                signals.append(row)
                break
        signals.sort(key=lambda r: (-(r["rs"] or 0), r["risk_pct"]))
        open_trades.sort(key=lambda r: r["since"], reverse=True)
        pct = [t["pct"] for t in closed]
        rr = [t["r"] for t in closed]
        wins = [p for p in pct if p > 0]
        losses = [p for p in pct if p <= 0]
        bt = {"trades": len(closed), "win_pct": round(100 * len(wins) / len(pct), 1) if pct else None,
              "avg_pct": round(float(np.mean(pct)), 2) if pct else None, "avg_r": round(float(np.mean(rr)), 2) if rr else None,
              "avg_win": round(float(np.mean(wins)), 2) if wins else None, "avg_loss": round(float(np.mean(losses)), 2) if losses else None,
              "profit_factor": round(float(sum(wins) / -sum(losses)), 2) if wins and losses and sum(losses) < 0 else None,
              "from": min((t["in"] for t in closed), default=None), "to": max((t["out"] for t in closed), default=None),
              "recent": sorted(closed, key=lambda t: t["out"], reverse=True)[:12]}
        out_cards.append({**card, "signals": signals, "open": open_trades, "backtest": bt})
    reg_now = None if regime is None else {"state": regime.iloc[-1], "date": regime.index[-1].date().isoformat()}
    return {"as_of": max(x.index[-1] for x in daily.values()).date().isoformat(), "live": bool(live),
            "universe": len(daily), "regime": reg_now, "weekly_as_of": last_week_done, "cost_pct": COST_PCT,
            "cards": out_cards, "notes": notes[:10],
            "source": "Rules from the India Swing Trader example cards (MIT License); prices from the board's own scan."}
