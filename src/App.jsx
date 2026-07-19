import React, { useState } from 'react';
import { ShieldAlert, Activity, CheckCircle, ListFilter } from 'lucide-react';
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts';
import mockLogs from './mocks/securityLogs.json';

export default function App() {
  const [logs, setLogs] = useState(mockLogs);
  const [selectedLog, setSelectedLog] = useState(null); // 모달 제어용 상태

  // 대시보드 통계 계산
  const totalPcs = 14;
  const connectedPcs = 12;
  const todayThreatCount = logs.length;

  // 차트용 가짜 통계 데이터
  const chartData = [
    { name: 'Critical', count: logs.filter(l => l.severity === 'Critical').length },
    { name: 'Warning', count: logs.filter(l => l.severity === 'Warning').length },
    { name: 'Info', count: logs.filter(l => l.severity === 'Info').length },
  ];

  // 관리자 제어 UI 함수 (프로세스 킬 & 격리 명령)
  const handleAction = (actionType, pid) => {
    alert(`[${actionType}] PID: ${pid} 차단 명령이 백엔드로 전송되었습니다.`);
    setSelectedLog(null); // 모달 닫기
  };

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 p-6 font-sans">
      {/* 상단 타이틀 */}
      <header className="mb-8 border-b border-slate-800 pb-4">
        <h1 className="text-2xl font-bold text-red-500 flex items-center gap-2">
          <ShieldAlert /> 미디 EDR 관제 대시보드
        </h1>
      </header>

      {/* 1. 상단 통계 위젯 */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <div className="bg-slate-900 border border-slate-800 p-6 rounded-xl flex items-center justify-between">
          <div>
            <p className="text-slate-400 text-sm">전체 PC 연결 상태</p>
            <h3 className="text-2xl font-bold mt-1">{connectedPcs} / {totalPcs} <span className="text-emerald-500 text-sm">(온라인)</span></h3>
          </div>
          <Activity className="text-emerald-500 w-10 h-10" />
        </div>
        <div className="bg-slate-900 border border-slate-800 p-6 rounded-xl flex items-center justify-between">
          <div>
            <p className="text-slate-400 text-sm">오늘 발생한 보안 위협</p>
            <h3 className="text-2xl font-bold mt-1 text-red-500">{todayThreatCount} 건</h3>
          </div>
          <ShieldAlert className="text-red-500 w-10 h-10" />
        </div>
        <div className="bg-slate-900 border border-slate-800 p-6 rounded-xl flex items-center justify-between">
          <div>
            <p className="text-slate-400 text-sm">대응 완료 건수</p>
            <h3 className="text-2xl font-bold mt-1">0 건</h3>
          </div>
          <CheckCircle className="text-blue-500 w-10 h-10" />
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* 2. 경고 로그 리스트 테이블 */}
        <div className="lg:col-span-2 bg-slate-900 border border-slate-800 p-6 rounded-xl">
          <h2 className="text-lg font-semibold mb-4 flex items-center gap-2"><ListFilter /> 실시간 탐지 로그</h2>
          <div className="overflow-x-auto">
            <table className="w-full text-left border-collapse">
              <thead>
                <tr className="border-b border-slate-800 text-slate-400 text-sm">
                  <th className="pb-3">시간</th>
                  <th className="pb-3">카테고리</th>
                  <th className="pb-3">위험도</th>
                  <th className="pb-3">프로세스명</th>
                </tr>
              </thead>
              <tbody>
                {logs.map((log) => (
                  <tr 
                    key={log.alert_id} 
                    onClick={() => setSelectedLog(log)} // 클릭 시 모달 오픈
                    className="border-b border-slate-800/50 hover:bg-slate-800/30 cursor-pointer transition"
                  >
                    <td className="py-3 text-sm">{log.timestamp}</td>
                    <td className="py-3 text-sm">{log.category}</td>
                    <td className="py-3">
                      <span className={`px-2 py-1 rounded text-xs font-semibold ${
                        log.severity === 'Critical' ? 'bg-red-950 text-red-400 border border-red-800' : 'bg-yellow-950 text-yellow-400 border border-yellow-800'
                      }`}>
                        {log.severity}
                      </span>
                    </td>
                    <td className="py-3 text-sm font-mono">{log.process_name}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        {/* 3. 위협 수준별 통계 차트 */}
        <div className="bg-slate-900 border border-slate-800 p-6 rounded-xl">
          <h2 className="text-lg font-semibold mb-4">위협 수준별 통계</h2>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={chartData}>
                <XAxis dataKey="name" stroke="#94a3b8" />
                <YAxis stroke="#94a3b8" />
                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: 'none', borderRadius: '8px' }} />
                <Bar dataKey="count" fill="#ef4444" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      {/* 4. 상세 정보 조회 모달 및 관리자 대응 UI */}
      {selectedLog && (
        <div className="fixed inset-0 bg-black/75 backdrop-blur-sm flex items-center justify-center p-4 z-50">
          <div className="bg-slate-900 border border-slate-800 p-6 rounded-xl max-w-lg w-full">
            <h2 className="text-xl font-bold mb-4 text-red-400">🚨 위협 상세 분석 ({selectedLog.alert_id})</h2>
            
            <div className="space-y-3 mb-6 text-sm">
              <p><strong className="text-slate-400">탐지 시간:</strong> {selectedLog.timestamp}</p>
              <p><strong className="text-slate-400">위험 프로세스명:</strong> <span className="font-mono">{selectedLog.process_name} (PID: {selectedLog.pid})</span></p>
              <p><strong className="text-slate-400">실행 파일 경로:</strong> <code className="bg-slate-950 px-2 py-1 rounded text-red-300 font-mono block mt-1">{selectedLog.file_path}</code></p>
              <p><strong className="text-slate-400">파일 해시 (SHA-256):</strong> <span className="font-mono text-xs text-slate-300 block break-all">{selectedLog.hash_sha256}</span></p>
            </div>

            {/* 대응 버튼 레이아웃 */}
            <div className="flex gap-3 justify-end">
              <button 
                onClick={() => handleAction('PROCESS_KILL', selectedLog.pid)}
                className="bg-red-600 hover:bg-red-500 text-white px-4 py-2 rounded-lg font-semibold text-sm transition"
              >
                프로세스 킬 (Kill)
              </button>
              <button 
                onClick={() => handleAction('NETWORK_ISOLATE', selectedLog.pid)}
                className="bg-amber-600 hover:bg-amber-500 text-white px-4 py-2 rounded-lg font-semibold text-sm transition"
              >
                네트워크 격리
              </button>
              <button 
                onClick={() => setSelectedLog(null)}
                className="bg-slate-800 hover:bg-slate-700 text-slate-300 px-4 py-2 rounded-lg font-semibold text-sm transition"
              >
                닫기
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}