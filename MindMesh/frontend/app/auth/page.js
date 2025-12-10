"use client"
import AuthForm from '../../components/AuthForm'

export default function AuthPage() {
  return (
    <div className="max-w-md">
      <h2 className="text-2xl font-semibold mb-4">Sign in</h2>
      <AuthForm />
    </div>
  )
}
