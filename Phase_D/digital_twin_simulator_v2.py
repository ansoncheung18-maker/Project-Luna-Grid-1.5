# ============================================================
# 月球專案 Phase D：數位孿生模擬器（最終基準版）
# 版本：2.0（已對齊 Phase D 最終基準）
# 功能：模擬月球南極太陽能電廠在不同情境下的表現
# ============================================================

import math
import matplotlib.pyplot as plt
import numpy as np

print("=" * 60)
print("月球南極太陽能電廠 - 數位孿生模擬器（Phase D 最終基準）")
print("=" * 60)

# ============================================================
# 1. 基本參數設定
# ============================================================

total_area_km2 = 50
total_area_m2 = total_area_km2 * 1_000_000
efficiency = 0.48
solar_constant = 1361
sunlight_hours_per_year = 7000
baseline_annual_energy_twh = 217  # Phase D 報告基準年發電量（TWh/年）

peak_power_w = total_area_m2 * solar_constant * efficiency
peak_power_gw = peak_power_w / 1e9
theoretical_annual_energy_kwh = peak_power_w * sunlight_hours_per_year / 1000
theoretical_annual_energy_twh = theoretical_annual_energy_kwh / 1e9

print("\n【基本發電參數】")
print(f"有效集光面積：{total_area_km2} km²")
print(f"轉換效率：{efficiency * 100:.0f}%")
print(f"峰值功率：{peak_power_gw:.1f} GW")
print(f"理論年發電量（7,000 小時滿載）：{theoretical_annual_energy_twh:.1f} TWh/年")
print(f"Phase D 基準年發電量：{baseline_annual_energy_twh} TWh/年")

# ============================================================
# 2. 優化前：夜間儲能需求
# ============================================================

print("\n" + "=" * 60)
print("優化前：夜間儲能需求")
print("=" * 60)

night_duration_hours = 72
normal_efficiency = 0.95
normal_power_gw = peak_power_gw * normal_efficiency
night_energy_needed_original_gwh = normal_power_gw * night_duration_hours * 1000
battery_capacity_original_gwh = 100_000
battery_mass_original_tons = 5_000
launches_original = 64
cost_original_billion_usd = 100

print(f"最長夜間：{night_duration_hours} 小時")
print(f"正常功率：{normal_power_gw:.1f} GW")
print(f"夜間所需能量：{night_energy_needed_original_gwh:.0f} GWh")
print(f"原設計電池容量：{battery_capacity_original_gwh:.0f} GWh（質量：{battery_mass_original_tons} 噸）")
print(f"短缺：{night_energy_needed_original_gwh - battery_capacity_original_gwh:.0f} GWh")

# ============================================================
# 3. 優化方案：日間直接傳輸 + 外部/基地能源補足
# ============================================================

print("\n" + "=" * 60)
print("優化方案：日間直接傳輸 + 外部/基地能源補足（最終基準）")
print("=" * 60)

day_hours = 18
day_power_gw = normal_power_gw
day_direct_transfer_gwh = day_power_gw * day_hours * 1000
lunar_base_backup_gwh = 50_000

# 最終基準：電廠本體配置 0 GWh 電池，夜間由月球基地/外部能源補足
battery_capacity_final_gwh = 0
battery_mass_final_tons = 0
night_energy_needed_final_gwh = 0
launches_final = 56
cost_final_billion_usd = 92
operation_years = 15
earth_team_size = 15
annual_opex_million_usd = 11.0

print(f"日間直接傳輸時段：{day_hours} 小時，單日直接傳輸能量約 {day_direct_transfer_gwh:.0f} GWh")
print(f"月球基地/外部備援參考量：{lunar_base_backup_gwh:.0f} GWh")
print(f"最終基準夜間儲能需求：{night_energy_needed_final_gwh} GWh")
print(f"最終基準電池容量：{battery_capacity_final_gwh} GWh（電池質量：{battery_mass_final_tons} 噸）")
print(f"最終基準發射次數：{launches_final} 次，總成本：{cost_final_billion_usd} 億美元")
print(f"營運週期：{operation_years} 年（{earth_team_size} 人地球團隊，年營運成本約 {annual_opex_million_usd} 百萬美元）")

# ============================================================
# 4. 優化前 vs 最終基準對比
# ============================================================

print("\n" + "=" * 60)
print("優化前 vs 最終基準（Phase D）對比")
print("=" * 60)

print("\n| 項目 | 優化前 | 最終基準（Phase D） | 變化 |")
print("|:---|:---|:---|:---|")
print(f"| 夜間儲能需求 | {night_energy_needed_original_gwh:.0f} GWh | {night_energy_needed_final_gwh} GWh | -100% |")
print(f"| 電池容量 | {battery_capacity_original_gwh:.0f} GWh | {battery_capacity_final_gwh} GWh | -100% |")
print(f"| 電池質量 | {battery_mass_original_tons} 噸 | {battery_mass_final_tons} 噸 | -{battery_mass_original_tons} 噸 |")
print(f"| 發射次數 | {launches_original} 次 | {launches_final} 次 | {launches_final - launches_original} 次 |")
print(f"| 總成本 | {cost_original_billion_usd} 億美元 | {cost_final_billion_usd} 億美元 | {cost_final_billion_usd - cost_original_billion_usd} 億美元 |")

# ============================================================
# 5. 太陽風暴情境驗證（日間降載 + 基地/外部備援）
# ============================================================

print("\n" + "=" * 60)
print("驗證：太陽風暴下嘅表現（Phase D 最終基準架構）")
print("=" * 60)

storm_duration_hours = 48
storm_efficiency_loss = 0.50
night_load_reduction = 0.30
storm_power_gw = peak_power_gw * (1 - storm_efficiency_loss) * normal_efficiency
storm_energy_available_gwh = storm_power_gw * storm_duration_hours * 1000
storm_energy_with_backup_gwh = storm_energy_available_gwh + lunar_base_backup_gwh
storm_reduced_demand_gwh = normal_power_gw * night_load_reduction * storm_duration_hours * 1000

print(f"太陽風暴期間預估功率：{storm_power_gw:.1f} GW")
print(f"太陽風暴期間電廠發電：{storm_energy_available_gwh:.0f} GWh")
print(f"加上基地/外部備援後可用能量：{storm_energy_with_backup_gwh:.0f} GWh")

if storm_energy_with_backup_gwh >= storm_reduced_demand_gwh:
    print(f"✅ 太陽風暴期間（{storm_duration_hours} 小時）搭配備援與降載可維持供電")
else:
    print(f"⚠️ 太陽風暴期間短缺 {storm_reduced_demand_gwh - storm_energy_with_backup_gwh:.0f} GWh")

# ============================================================
# 6. 繪製對比圖
# ============================================================

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# 圖 1：夜間儲能需求對比
categories = ["優化前", "Phase D 最終基準"]
night_demand = [
    night_energy_needed_original_gwh / 1e6,
    night_energy_needed_final_gwh / 1e6,
]
bars1 = ax1.bar(categories, night_demand, color=["red", "green"])
ax1.set_ylabel("夜間儲能需求 (百萬 GWh)")
ax1.set_title("夜間儲能需求對比")
for bar, val in zip(bars1, night_demand):
    ax1.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.05,
        f"{val:.2f}",
        ha="center",
        va="bottom",
    )

# 圖 2：電池容量對比
categories2 = ["優化前", "Phase D 最終基準"]
battery_cap = [
    battery_capacity_original_gwh / 1000,
    battery_capacity_final_gwh / 1000,
]
bars2 = ax2.bar(categories2, battery_cap, color=["red", "green"])
ax2.set_ylabel("電池容量 (千 GWh)")
ax2.set_title("電池容量對比")
for bar, val in zip(bars2, battery_cap):
    ax2.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 1,
        f"{val:.0f}",
        ha="center",
        va="bottom",
    )

plt.tight_layout()
plt.savefig("optimization_comparison.png", dpi=150)
print("\n✅ 優化對比圖已儲存：optimization_comparison.png")

# ============================================================
# 7. 總結
# ============================================================

print("\n" + "=" * 60)
print("總結（Phase D 最終基準）")
print("=" * 60)
print(
    f"""
✅ 確立最終基準：日間直接傳輸 + 外部/基地能源補足
✅ 夜間儲能需求與電池容量降至 {battery_capacity_final_gwh} GWh（電池質量 {battery_mass_final_tons} 噸）
✅ 發射次數調整為 {launches_final} 次，總成本約 {cost_final_billion_usd} 億美元
✅ 基準年發電量為 {baseline_annual_energy_twh} TWh/年，營運週期 {operation_years} 年（{earth_team_size} 人地球團隊，年營運成本約 {annual_opex_million_usd} 百萬美元）

發現：月球南極夜間長達 72 小時，依賴高容量電池儲存全量夜間需求不切實際。
建議：電廠以日間直接傳輸為主，夜間由月球基地或外部能源補足。
"""
)
