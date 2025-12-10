import useSWR from 'swr'

const fetcher = (url) => fetch(url).then(r=>r.json())

export default function TrendingWidget(){
  const { data } = useSWR('/api/trending/keywords', fetcher, { refreshInterval: 5000 })
  const kws = data?.keywords || []
  return (
    <div className="bg-white p-4 rounded shadow-sm">
      <h4 className="font-semibold mb-2">Top Keywords</h4>
      <div className="flex flex-wrap gap-2">
        {kws.map((k, i) => <span key={i} className="px-3 py-1 bg-gray-100 rounded">{k}</span>)}
      </div>
    </div>
  )
}
