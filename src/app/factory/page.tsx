"use client";

import React, { useEffect, useState } from 'react';
import axios from 'axios';
import styles from './page.module.css';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';
import { Line } from 'react-chartjs-2';

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
);

interface InventoryItem {
  name: string;
  type: 'finished' | 'raw';
  current_stock: number;
}

interface DashboardData {
  history: any[];
  predictions: number[];
}

interface ForecastPrediction {
  date: string;
  day_name: string;
  predicted_quantity: number;
  lower_bound: number;
  upper_bound: number;
}

interface MLForecastData {
  forecast_start_date: string;
  forecast_end_date: string;
  predictions: ForecastPrediction[];
  summary: {
    total_7day_demand: number;
    average_daily_demand: number;
    min_daily_demand: number;
    max_daily_demand: number;
  };
  model_info: {
    r2_score: number;
    mae: number;
    rmse: number;
  };
}

interface PriceAnalysisData {
  price_trend: Array<{
    date: string;
    avg_price: number;
    min_price: number;
    max_price: number;
    quantity: number;
    profit: number;
  }>;
  summary: {
    current_avg_price: number;
    price_change_30d: number;
    price_change_pct: number;
    avg_price_30d: number;
    min_price_30d: number;
    max_price_30d: number;
    total_quantity_30d: number;
    total_profit_30d: number;
    avg_profit_margin: number;
  };
  by_product: Array<{
    product: string;
    avg_price: number;
    total_sold: number;
    total_profit: number;
    profit_margin: number;
    revenue: number;
  }>;
  recommendations: Array<{
    type: 'success' | 'warning' | 'info';
    title: string;
    message: string;
    impact: 'high' | 'medium' | 'low';
    action: string;
  }>;
}

// Client-side cache to prevent redundant API calls
const dashboardCache: Record<string, { data: any; timestamp: number }> = {};
const CACHE_TTL = 5 * 60 * 1000; // 5 minutes in ms

const Dashboard = () => {
  const [inventory, setInventory] = useState<InventoryItem[]>([]);
  const [selectedItemName, setSelectedItemName] = useState<string>('ML Forecast');
  const [dashboardData, setDashboardData] = useState<DashboardData | null>(null);
  const [mlForecastData, setMlForecastData] = useState<MLForecastData | null>(null);
  const [priceAnalysisData, setPriceAnalysisData] = useState<PriceAnalysisData | null>(null);
  const [riskAlert, setRiskAlert] = useState<string | null>(null);
  const [summaryStats, setSummaryStats] = useState({ currentStock: 0, predictedDemand: 0 });
  const [isLoading, setIsLoading] = useState<boolean>(false);
  const [allProductsCache, setAllProductsCache] = useState<any>(null);

  useEffect(() => {
    fetchInventory();
    fetchMLForecast();
  }, []);

  const fetchMLForecast = async () => {
    setIsLoading(true);
    try {
      const today = new Date().toISOString().split('T')[0];
      const response = await axios.get(`http://localhost:5000/forecast/next7days?start_date=${today}`);

      if (response.data.success) {
        const forecast = response.data.forecast;
        setMlForecastData(forecast);

        // Update summary stats with ML forecast
        const totalDemand = Math.round(forecast.summary.total_7day_demand);
        setSummaryStats(prev => ({ ...prev, predictedDemand: totalDemand }));

        // Convert ML forecast to dashboard format
        const predictions = forecast.predictions.map((p: ForecastPrediction) =>
          Math.round(p.predicted_quantity)
        );

        setDashboardData({
          history: [],
          predictions: predictions
        });
      }
    } catch (error) {
      console.error('Error fetching ML forecast:', error);
    } finally {
      setIsLoading(false);
    }
  };

  const fetchPriceAnalysis = async () => {
    setIsLoading(true);
    try {
      const response = await axios.get('http://localhost:5000/analysis/price-trends');

      if (response.data.success) {
        const analysis = response.data.analysis;
        setPriceAnalysisData(analysis);

        // Update summary stats with price analysis
        setSummaryStats({
          currentStock: 0,
          predictedDemand: analysis.summary.total_quantity_30d
        });

        // Convert price trend to chart format
        const priceValues = analysis.price_trend.map((p: any) => p.avg_price);
        setDashboardData({
          history: [],
          predictions: priceValues
        });
      }
    } catch (error) {
      console.error('Error fetching price analysis:', error);
    } finally {
      setIsLoading(false);
    }
  };

  const fetchInventory = async () => {
    try {
      const response = await axios.get('http://127.0.0.1:8000/inventory');
      setInventory(response.data.inventory);
      if (selectedItemName === 'All Products' && response.data.inventory.length > 0) {
        const finishedGoods = response.data.inventory.filter((i: any) => i.type === 'finished');
        const totalStock = finishedGoods.reduce((sum: number, i: any) => sum + i.current_stock, 0);
        setSummaryStats(prev => ({ ...prev, currentStock: totalStock }));
      }
    } catch (error) {
      console.error('Error fetching inventory:', error);
    }
  };

  useEffect(() => {
    if (selectedItemName === 'All Products' && inventory.length > 0) {
      handleAllProductsView();
    }
  }, [inventory]);

  const handleMLForecastView = () => {
    setSelectedItemName('ML Forecast');
    setPriceAnalysisData(null);
    fetchMLForecast();
  };

  const handlePriceAnalysisView = () => {
    setSelectedItemName('Price Analysis');
    setMlForecastData(null);
    fetchPriceAnalysis();
  };

  const handleAllProductsView = async () => {
    if (isLoading) return;

    setSelectedItemName('All Products');
    const finishedGoods = inventory.filter(item => item.type === 'finished');
    if (finishedGoods.length === 0) return;

    if (allProductsCache) {
      const { data, timestamp } = allProductsCache;
      if (Date.now() - timestamp < CACHE_TTL) {
        setDashboardData(data.dashboardData);
        setSummaryStats(data.summaryStats);
        setRiskAlert(null);
        return;
      }
    }

    setIsLoading(true);
    try {
      const response = await axios.get(`http://127.0.0.1:8000/dashboard/all`);
      const allResults = response.data;

      let combinedPredictions = [0, 0, 0, 0, 0, 0, 0];
      let totalStock = 0;

      Object.keys(allResults).forEach(itemName => {
        const itemData = allResults[itemName];
        itemData.predictions.forEach((val: number, idx: number) => {
          if (combinedPredictions[idx] !== undefined) {
            combinedPredictions[idx] += val;
          }
        });
        totalStock += itemData.current_stock;
      });

      const totalPredicted = combinedPredictions.reduce((a, b) => a + b, 0);

      const newDashboardData = { history: [], predictions: combinedPredictions };
      const newSummaryStats = { currentStock: totalStock, predictedDemand: Math.round(totalPredicted) };

      setDashboardData(newDashboardData);
      setSummaryStats(newSummaryStats);
      setRiskAlert(null);

      setAllProductsCache({
        data: { dashboardData: newDashboardData, summaryStats: newSummaryStats },
        timestamp: Date.now()
      });
    } catch (e) {
      console.error("Error fetching all predictions summary:", e);
    } finally {
      setIsLoading(false);
    }
  };

  const handleItemClick = async (item: InventoryItem) => {
    if (isLoading) return;

    setSelectedItemName(item.name);

    const cached = dashboardCache[item.name];
    if (cached && Date.now() - cached.timestamp < CACHE_TTL) {
      setDashboardData(cached.data.dashboardData);
      setSummaryStats(cached.data.summaryStats);
      setRiskAlert(cached.data.riskAlert);
      return;
    }

    setIsLoading(true);
    setDashboardData(null);
    setRiskAlert(null);

    try {
      const response = await axios.get(`http://127.0.0.1:8000/dashboard?item_name=${item.name}`);
      setDashboardData(response.data);

      const totalPredictedOutflow = response.data.predictions.reduce((a: number, b: number) => a + b, 0);
      setSummaryStats({
        currentStock: Math.round(item.current_stock),
        predictedDemand: Math.round(totalPredictedOutflow)
      });

      let newRiskAlert: string | null = null;
      if (Math.round(item.current_stock) < totalPredictedOutflow) {
        newRiskAlert = `Warning: Stock (${Math.round(item.current_stock)}) is below predicted 7-day demand (${Math.round(totalPredictedOutflow)})!`;
        setRiskAlert(newRiskAlert);
      }

      dashboardCache[item.name] = {
        data: {
          dashboardData: response.data,
          summaryStats: { currentStock: item.current_stock, predictedDemand: Math.round(totalPredictedOutflow) },
          riskAlert: newRiskAlert
        },
        timestamp: Date.now()
      };
    } catch (error) {
      console.error('Error fetching dashboard data:', error);
    } finally {
      setIsLoading(false);
    }
  };

  const handleAction = async (action: 'sell' | 'produce' | 'stock-up', itemName: string, qty: number) => {
    try {
      let endpoint = 'http://127.0.0.1:8000/';
      let body: any = { qty };

      if (action === 'sell') {
        endpoint += 'sell';
        body.shoe_name = itemName;
      } else if (action === 'produce') {
        endpoint += 'produce';
        body.shoe_name = itemName;
      } else {
        endpoint += 'stock-up';
        body.item_name = itemName;
      }

      await axios.post(endpoint, body);

      delete dashboardCache[itemName];
      setAllProductsCache(null);

      const invResponse = await axios.get('http://127.0.0.1:8000/inventory');
      setInventory(invResponse.data.inventory);

      const newStock = invResponse.data.inventory.find((i: any) => i.name === itemName)?.current_stock || 0;
      setSummaryStats(prev => ({ ...prev, currentStock: Math.round(newStock) }));

    } catch (error: any) {
      console.error(`Error performing ${action}:`, error);
      alert(error.response?.data?.detail || `Failed to ${action} ${itemName}`);
    }
  };

  return (
    <div className={styles.dashboard}>
      <div className={styles.sidebar}>
        <div className={styles.sidebarHeader}>
          <span className={styles.icon}>🛒</span>
          <h2>Products</h2>
        </div>

        <div className={styles.itemList}>
          <div
            className={`${styles.item} ${styles.mlForecastItem} ${selectedItemName === 'ML Forecast' ? styles.active : ''}`}
            onClick={handleMLForecastView}
          >
            ML Forecast (Time Series)
          </div>

          <div
            className={`${styles.item} ${styles.priceAnalysisItem} ${selectedItemName === 'Price Analysis' ? styles.active : ''}`}
            onClick={handlePriceAnalysisView}
          >
            💰 Price Trends (30 Days)
          </div>

          {inventory.filter(item => item.type === 'finished').map(item => (
            <div
              key={item.name}
              className={`${styles.item} ${selectedItemName === item.name ? styles.active : ''}`}
              onClick={() => handleItemClick(item)}
            >
              {item.name}
            </div>
          ))}

          <div
            className={`${styles.item} ${styles.combinedItem} ${selectedItemName === 'All Products' ? styles.active : ''}`}
            onClick={handleAllProductsView}
          >
            <span className={styles.icon}>📊</span>
            All Products
          </div>
        </div>

        <div className={styles.rawMaterials}>
          <h3 className={styles.sectionTitle}>Raw Materials</h3>
          {inventory.filter(item => item.type === 'raw').map(item => (
            <div
              key={item.name}
              className={`${styles.item} ${selectedItemName === item.name ? styles.active : ''}`}
              onClick={() => handleItemClick(item)}
            >
              {item.name}
            </div>
          ))}
        </div>
      </div>

      <div className={styles.mainView}>
        <header className={styles.mainHeader}>
          <h1>Inventory AI: {selectedItemName}</h1>
          {selectedItemName === 'ML Forecast' && mlForecastData && (
            <div style={{ fontSize: '0.9rem', color: '#666', marginTop: '0.5rem' }}>
              Model Accuracy: R² = {(mlForecastData.model_info.r2_score * 100).toFixed(1)}% |
              MAE = ±{mlForecastData.model_info.mae.toFixed(2)} units
            </div>
          )}
          {selectedItemName === 'Price Analysis' && priceAnalysisData && (
            <div style={{ fontSize: '0.9rem', color: '#666', marginTop: '0.5rem' }}>
              Last 30 Days Analysis | Data Range: {priceAnalysisData.price_trend[0]?.date} to {priceAnalysisData.price_trend[priceAnalysisData.price_trend.length - 1]?.date}
            </div>
          )}
        </header>

        {riskAlert && <div className={styles.alertBanner} style={{ marginBottom: '1rem' }}>{riskAlert}</div>}

        <section className={styles.statsGrid}>
          <div className={styles.statCard}>
            <h3>Current Stock</h3>
            <p className={styles.statValue}>{summaryStats.currentStock} units</p>
          </div>
          <div className={styles.statCard}>
            <h3>Predicted Demand (Next 7 Days)</h3>
            <p className={styles.statValue}>{summaryStats.predictedDemand} units</p>
          </div>
          {selectedItemName === 'ML Forecast' && mlForecastData && (
            <>
              <div className={styles.statCard}>
                <h3>Average Daily Demand</h3>
                <p className={styles.statValue}>{Math.round(mlForecastData.summary.average_daily_demand)} units</p>
              </div>
              <div className={styles.statCard}>
                <h3>Peak Day Demand</h3>
                <p className={styles.statValue}>{Math.round(mlForecastData.summary.max_daily_demand)} units</p>
              </div>
            </>
          )}
          {selectedItemName === 'Price Analysis' && priceAnalysisData && (
            <>
              <div className={styles.statCard}>
                <h3>Current Avg Price</h3>
                <p className={styles.statValue}>₹{priceAnalysisData.summary.current_avg_price.toFixed(2)}</p>
              </div>
              <div className={styles.statCard}>
                <h3>30-Day Price Change</h3>
                <p className={styles.statValue} style={{ color: priceAnalysisData.summary.price_change_pct >= 0 ? '#10b981' : '#ef4444' }}>
                  {priceAnalysisData.summary.price_change_pct >= 0 ? '+' : ''}{priceAnalysisData.summary.price_change_pct.toFixed(2)}%
                </p>
              </div>
              <div className={styles.statCard}>
                <h3>Total Quantity (30d)</h3>
                <p className={styles.statValue}>{priceAnalysisData.summary.total_quantity_30d.toLocaleString()} units</p>
              </div>
              <div className={styles.statCard}>
                <h3>Total Profit (30d)</h3>
                <p className={styles.statValue}>₹{priceAnalysisData.summary.total_profit_30d.toLocaleString()}</p>
              </div>
            </>
          )}
        </section>

        {/* Stock Health Alert - Above Chart */}
        {selectedItemName === 'ML Forecast' && mlForecastData && (
          <div className={summaryStats.currentStock < summaryStats.predictedDemand
            ? styles.stockAlertDanger
            : styles.stockAlertHealthy}>
            <div className={styles.stockAlertIcon}>
              {summaryStats.currentStock < summaryStats.predictedDemand ? '⚠️' : '✅'}
            </div>
            <div className={styles.stockAlertContent}>
              <h3 className={styles.stockAlertTitle}>
                {summaryStats.currentStock < summaryStats.predictedDemand
                  ? '⚠️ Stock Alert: Restock Needed'
                  : '✅ Healthy Stock Level'}
              </h3>
              <p className={styles.stockAlertMessage}>
                {summaryStats.currentStock < summaryStats.predictedDemand
                  ? `Current stock (${summaryStats.currentStock} units) is below predicted 7-day demand (${summaryStats.predictedDemand} units). Consider restocking to avoid stockouts.`
                  : `Current stock (${summaryStats.currentStock} units) is sufficient to meet predicted 7-day demand (${summaryStats.predictedDemand} units). Stock levels are healthy.`}
              </p>
            </div>
          </div>
        )}

        {/* AI Recommendations Section */}
        {selectedItemName === 'Price Analysis' && priceAnalysisData && priceAnalysisData.recommendations && priceAnalysisData.recommendations.length > 0 && (
          <div className={styles.recommendationsSection}>
            <h2 className={styles.recommendationsTitle}>🤖 AI-Powered Profit Recommendations</h2>
            <div className={styles.recommendationsGrid}>
              {priceAnalysisData.recommendations.map((rec, index) => (
                <div
                  key={index}
                  className={`${styles.recommendationCard} ${styles[`recommendation${rec.type.charAt(0).toUpperCase() + rec.type.slice(1)}`]}`}
                >
                  <div className={styles.recommendationHeader}>
                    <span className={styles.recommendationIcon}>
                      {rec.type === 'success' ? '✅' : rec.type === 'warning' ? '⚠️' : 'ℹ️'}
                    </span>
                    <div>
                      <h3 className={styles.recommendationTitle}>{rec.title}</h3>
                      <span className={`${styles.impactBadge} ${styles[`impact${rec.impact.charAt(0).toUpperCase() + rec.impact.slice(1)}`]}`}>
                        {rec.impact.toUpperCase()} IMPACT
                      </span>
                    </div>
                  </div>
                  <p className={styles.recommendationMessage}>{rec.message}</p>
                  <div className={styles.recommendationAction}>
                    <strong>Action:</strong> {rec.action}
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        <div className={styles.chartContainer}>
          {isLoading && (
            <div className={styles.loadingOverlay}>
              <div className={styles.spinner}></div>
              <span>Updating Forecast...</span>
            </div>
          )}

          {dashboardData && (
            <div className={styles.chartSection}>
              <div className={styles.chartHeader}>
                <span className={styles.legendColor}></span>
                <span>
                  {selectedItemName === 'Price Analysis' ? 'Average Unit Price Trend (₹)' : 'Forecast'}: {selectedItemName}
                </span>
                {selectedItemName === 'ML Forecast' && (
                  <span style={{ marginLeft: '1rem', fontSize: '0.85rem', color: '#666' }}>
                    (Based on last 7 days of 2024 data)
                  </span>
                )}
                {selectedItemName === 'Price Analysis' && (
                  <span style={{ marginLeft: '1rem', fontSize: '0.85rem', color: '#666' }}>
                    (Last 30 Days)
                  </span>
                )}
              </div>
              <div className={styles.chartWrapper}>
                <Line
                  options={{
                    responsive: true,
                    maintainAspectRatio: false,
                    scales: {
                      y: {
                        beginAtZero: false,
                        grid: { color: '#f0f0f0' },
                        title: {
                          display: true,
                          text: selectedItemName === 'Price Analysis' ? 'Price (₹)' : 'Quantity'
                        }
                      },
                      x: { grid: { display: false } }
                    },
                    plugins: {
                      legend: { display: false },
                      tooltip: {
                        callbacks: {
                          afterLabel: (context) => {
                            if (selectedItemName === 'ML Forecast' && mlForecastData) {
                              const pred = mlForecastData.predictions[context.dataIndex];
                              if (pred) {
                                return [
                                  `Date: ${pred.date}`,
                                  `Day: ${pred.day_name}`,
                                  `Range: ${Math.round(pred.lower_bound)} - ${Math.round(pred.upper_bound)} units`
                                ];
                              }
                            }
                            if (selectedItemName === 'Price Analysis' && priceAnalysisData) {
                              const trend = priceAnalysisData.price_trend[context.dataIndex];
                              if (trend) {
                                return [
                                  `Date: ${trend.date}`,
                                  `Min: ₹${trend.min_price.toFixed(2)}`,
                                  `Max: ₹${trend.max_price.toFixed(2)}`,
                                  `Quantity: ${trend.quantity} units`,
                                  `Profit: ₹${trend.profit.toLocaleString()}`
                                ];
                              }
                            }
                            return '';
                          }
                        }
                      }
                    }
                  }}
                  data={{
                    labels: selectedItemName === 'ML Forecast' && mlForecastData
                      ? mlForecastData.predictions.map(p => p.day_name)
                      : selectedItemName === 'Price Analysis' && priceAnalysisData
                        ? priceAnalysisData.price_trend.map(p => new Date(p.date).toLocaleDateString('en-US', { month: 'short', day: 'numeric' }))
                        : ['Today', 'Tomorrow', 'Day 3', 'Day 4', 'Day 5', 'Day 6', 'Day 7'],
                    datasets: [
                      {
                        label: selectedItemName === 'Price Analysis' ? 'Avg Unit Price (₹)' : 'Forecast',
                        data: dashboardData.predictions,
                        borderColor: selectedItemName === 'ML Forecast' ? '#10b981' : selectedItemName === 'Price Analysis' ? '#f59e0b' : '#3b82f6',
                        backgroundColor: selectedItemName === 'ML Forecast' ? 'rgba(16, 185, 129, 0.1)' : selectedItemName === 'Price Analysis' ? 'rgba(245, 158, 11, 0.1)' : 'rgba(59, 130, 246, 0.1)',
                        fill: true,
                        tension: 0.4,
                        pointRadius: 5,
                        pointBackgroundColor: selectedItemName === 'ML Forecast' ? '#10b981' : selectedItemName === 'Price Analysis' ? '#f59e0b' : '#3b82f6'
                      },
                    ],
                  }}
                />
              </div>
            </div>
          )}
        </div>

        {/* AI Explanation - Below Chart for ML Forecast */}
        {selectedItemName === 'ML Forecast' && mlForecastData && dashboardData && (
          <div className={styles.aiExplanationSection}>
            <h3 className={styles.aiExplanationTitle}>🤖 AI Prediction Explanation</h3>
            <div className={styles.aiExplanationContent}>
              <div className={styles.explanationBlock}>
                <h4>📊 How This Prediction Was Made:</h4>
                <p>
                  This forecast is generated using a <strong>Time Series Machine Learning Model</strong> trained on historical sales data from 2023-2024.
                  The model analyzed <strong>367 days</strong> of sales patterns to predict the next 7 days.
                </p>
              </div>

              <div className={styles.explanationBlock}>
                <h4>🔍 What the Model Analyzed:</h4>
                <ul className={styles.explanationList}>
                  <li><strong>Historical Patterns:</strong> Last 7 days of 2024 data (Dec 25-31, 2024)</li>
                  <li><strong>Day-of-Week Trends:</strong> Sales patterns for each weekday (Mon-Sun)</li>
                  <li><strong>Moving Averages:</strong> 3-day and 7-day rolling averages to smooth trends</li>
                  <li><strong>Seasonal Patterns:</strong> Weekly and monthly demand cycles</li>
                </ul>
              </div>

              <div className={styles.explanationBlock}>
                <h4>📈 Why These Numbers?</h4>
                <p>
                  The predicted 7-day demand of <strong>{summaryStats.predictedDemand} units</strong> is based on:
                </p>
                <ul className={styles.explanationList}>
                  <li>
                    <strong>Average Daily Demand:</strong> {Math.round(mlForecastData.summary.average_daily_demand)} units/day
                    (calculated from historical patterns)
                  </li>
                  <li>
                    <strong>Peak Day:</strong> {Math.round(mlForecastData.summary.max_daily_demand)} units
                    (highest predicted day, likely {mlForecastData.predictions.reduce((max, p) =>
                      p.predicted_quantity > max.predicted_quantity ? p : max
                    ).day_name})
                  </li>
                  <li>
                    <strong>Low Day:</strong> {Math.round(mlForecastData.summary.min_daily_demand)} units
                    (lowest predicted day, likely {mlForecastData.predictions.reduce((min, p) =>
                      p.predicted_quantity < min.predicted_quantity ? p : min
                    ).day_name})
                  </li>
                </ul>
              </div>

              <div className={styles.explanationBlock}>
                <h4>🎯 Model Confidence:</h4>
                <div className={styles.confidenceMetrics}>
                  <div className={styles.confidenceItem}>
                    <span className={styles.confidenceLabel}>Accuracy (R²):</span>
                    <span className={styles.confidenceValue}>
                      {(mlForecastData.model_info.r2_score * 100).toFixed(1)}%
                    </span>
                    <span className={styles.confidenceBadge}>
                      {mlForecastData.model_info.r2_score >= 0.7 ? '✅ High' :
                        mlForecastData.model_info.r2_score >= 0.5 ? '⚠️ Moderate' : '❌ Low'}
                    </span>
                  </div>
                  <div className={styles.confidenceItem}>
                    <span className={styles.confidenceLabel}>Avg Error (MAE):</span>
                    <span className={styles.confidenceValue}>
                      ±{mlForecastData.model_info.mae.toFixed(2)} units
                    </span>
                    <span className={styles.confidenceDescription}>
                      (Predictions typically off by this amount)
                    </span>
                  </div>
                </div>
              </div>

              <div className={styles.explanationBlock}>
                <h4>💡 What This Means for You:</h4>
                <div className={styles.actionableInsights}>
                  {summaryStats.currentStock < summaryStats.predictedDemand ? (
                    <div className={styles.insightWarning}>
                      <strong>⚠️ Action Required:</strong> Your current stock ({summaryStats.currentStock} units)
                      may not be enough to meet predicted demand ({summaryStats.predictedDemand} units).
                      Consider producing or ordering <strong>{summaryStats.predictedDemand - summaryStats.currentStock} more units</strong> to avoid stockouts.
                    </div>
                  ) : (
                    <div className={styles.insightSuccess}>
                      <strong>✅ Stock Sufficient:</strong> Your current stock ({summaryStats.currentStock} units)
                      should comfortably meet predicted demand ({summaryStats.predictedDemand} units).
                      You have a buffer of <strong>{summaryStats.currentStock - summaryStats.predictedDemand} units</strong>.
                    </div>
                  )}

                  <div className={styles.insightInfo}>
                    <strong>📊 Confidence Range:</strong> Actual demand will likely fall between{' '}
                    <strong>{Math.round(summaryStats.predictedDemand - mlForecastData.model_info.mae * 7)}</strong> and{' '}
                    <strong>{Math.round(summaryStats.predictedDemand + mlForecastData.model_info.mae * 7)}</strong> units
                    (based on model error margin).
                  </div>
                </div>
              </div>

              <div className={styles.explanationFooter}>
                <small>
                  💡 <strong>Note:</strong> This prediction is based on historical patterns. Actual demand may vary due to
                  external factors like promotions, holidays, market conditions, or unexpected events.
                </small>
              </div>
            </div>
          </div>
        )}

        {/* Product Performance Section */}
        {selectedItemName === 'Price Analysis' && priceAnalysisData && priceAnalysisData.by_product && priceAnalysisData.by_product.length > 0 && (
          <div className={styles.productPerformanceSection}>
            <h2 className={styles.sectionTitle}>📊 Product Performance Analysis</h2>
            <div className={styles.productTables}>
              <div className={styles.productTableContainer}>
                <h3 className={styles.tableTitle}>🏆 Top Performers (By Profit)</h3>
                <table className={styles.productTable}>
                  <thead>
                    <tr>
                      <th>Product</th>
                      <th>Avg Price</th>
                      <th>Total Sold</th>
                      <th>Total Profit</th>
                      <th>Margin %</th>
                    </tr>
                  </thead>
                  <tbody>
                    {priceAnalysisData.by_product.slice(0, 5).map((product, index) => (
                      <tr key={index} className={index === 0 ? styles.topProduct : ''}>
                        <td className={styles.productName}>{product.product}</td>
                        <td>₹{product.avg_price.toFixed(2)}</td>
                        <td>{product.total_sold.toLocaleString()}</td>
                        <td className={styles.profitCell}>₹{product.total_profit.toLocaleString()}</td>
                        <td>
                          <span className={`${styles.marginBadge} ${product.profit_margin >= 25 ? styles.goodMargin : product.profit_margin >= 15 ? styles.okMargin : styles.lowMargin}`}>
                            {product.profit_margin.toFixed(1)}%
                          </span>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        )}

        {selectedItemName !== 'All Products' && selectedItemName !== 'ML Forecast' && selectedItemName !== 'Price Analysis' && (
          <div className={styles.actionSection}>
            <h3>Actions</h3>
            <div className={styles.actions}>
              {inventory.find(i => i.name === selectedItemName)?.type === 'finished' ? (
                <>
                  <button className={styles.btnSell} onClick={() => handleAction('sell', selectedItemName, 10)}>Sell 10</button>
                  <button className={styles.btnProduce} onClick={() => handleAction('produce', selectedItemName, 20)}>Produce 20</button>
                </>
              ) : (
                <button className={styles.btnOrder} onClick={() => handleAction('stock-up', selectedItemName, 100)}>Buy from Vendor +100</button>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default Dashboard;
