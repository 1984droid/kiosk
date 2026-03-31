import { useEffect, useRef } from 'react'
import { motion, useSpring, useTransform } from 'framer-motion'

interface AnimatedNumberProps {
  value: number
  decimals?: number
  prefix?: string
  suffix?: string
  className?: string
  duration?: number
}

export const AnimatedNumber = ({
  value,
  decimals = 0,
  prefix = '',
  suffix = '',
  className = '',
  duration = 1,
}: AnimatedNumberProps) => {
  const spring = useSpring(0, { duration: duration * 1000 })
  const display = useTransform(spring, (current) =>
    formatNumber(current, decimals, prefix, suffix)
  )

  const prevValue = useRef(0)

  useEffect(() => {
    if (prevValue.current !== value) {
      spring.set(value)
      prevValue.current = value
    }
  }, [value, spring])

  return (
    <motion.span className={`font-mono tabular-nums ${className}`}>
      {display}
    </motion.span>
  )
}

function formatNumber(
  value: number,
  decimals: number,
  prefix: string,
  suffix: string
): string {
  const formatted = value.toLocaleString('en-US', {
    minimumFractionDigits: decimals,
    maximumFractionDigits: decimals,
  })
  return `${prefix}${formatted}${suffix}`
}
