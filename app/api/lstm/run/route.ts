import { NextRequest, NextResponse } from 'next/server'
import { exec } from 'child_process'
import { promisify } from 'util'
import { existsSync } from 'fs'
import { join } from 'path'

const execAsync = promisify(exec)

export async function POST(request: NextRequest) {
  const startTime = Date.now()
  console.log('='.repeat(70))
  console.log('API: LSTM Pipeline Run Request Received')
  console.log('='.repeat(70))
  
  try {
    const body = await request.json()
    console.log('Request body:', JSON.stringify(body, null, 2))
    
    const { top_k, train_end_date, test_end_date } = body

    // Validate parameters
    console.log('Validating parameters...')
    if (!top_k || !train_end_date || !test_end_date) {
      console.error('Missing required parameters')
      return NextResponse.json(
        { 
          error: 'Missing required parameters',
          received: { top_k, train_end_date, test_end_date },
          required: ['top_k', 'train_end_date', 'test_end_date']
        },
        { status: 400 }
      )
    }

    // Validate dates
    console.log('Validating dates...')
    const trainDate = new Date(train_end_date)
    const testDate = new Date(test_end_date)
    
    console.log(`Train date: ${trainDate.toISOString()}`)
    console.log(`Test date: ${testDate.toISOString()}`)
    
    if (isNaN(trainDate.getTime()) || isNaN(testDate.getTime())) {
      console.error('Invalid date format')
      return NextResponse.json(
        { 
          error: 'Invalid date format',
          train_end_date,
          test_end_date
        },
        { status: 400 }
      )
    }

    if (trainDate >= testDate) {
      console.error('Date validation failed: train_end_date must be before test_end_date')
      return NextResponse.json(
        { 
          error: 'train_end_date must be before test_end_date',
          train_end_date: trainDate.toISOString(),
          test_end_date: testDate.toISOString()
        },
        { status: 400 }
      )
    }

    // Format dates for Python
    const trainStr = trainDate.toISOString().split('T')[0]
    const testStr = testDate.toISOString().split('T')[0]
    console.log(`Formatted dates - Train: ${trainStr}, Test: ${testStr}`)

    // Use the real-time predictions script that runs everything automatically
    const scriptPath = join(process.cwd(), 'run_realtime_predictions.py')
    console.log(`Checking for script: ${scriptPath}`)
    
    if (!existsSync(scriptPath)) {
      console.error(`Pipeline script not found: ${scriptPath}`)
      return NextResponse.json(
        {
          error: 'Pipeline script not found',
          path: scriptPath,
          cwd: process.cwd()
        },
        { status: 500 }
      )
    }
    console.log('✓ Pipeline script found')

    // Build command - run_realtime_predictions.py runs everything automatically
    const command = `py run_realtime_predictions.py`
    console.log(`Executing command: ${command}`)
    console.log(`Working directory: ${process.cwd()}`)
    
    // Run pipeline with detailed logging
    const { stdout, stderr } = await execAsync(command, {
      cwd: process.cwd(),
      maxBuffer: 10 * 1024 * 1024, // 10MB
      timeout: 1800000, // 30 minutes
    })

    const executionTime = ((Date.now() - startTime) / 1000).toFixed(2)
    console.log(`Pipeline execution completed in ${executionTime} seconds`)

    // Log outputs
    if (stdout) {
      console.log('--- Pipeline STDOUT ---')
      // Log last 100 lines to avoid overwhelming console
      const lines = stdout.split('\n')
      if (lines.length > 100) {
        console.log(`... (${lines.length - 100} lines omitted) ...`)
        console.log(lines.slice(-100).join('\n'))
      } else {
        console.log(stdout)
      }
      console.log('--- End STDOUT ---')
    }

    if (stderr) {
      console.log('--- Pipeline STDERR ---')
      const lines = stderr.split('\n')
      if (lines.length > 100) {
        console.log(`... (${lines.length - 100} lines omitted) ...`)
        console.log(lines.slice(-100).join('\n'))
      } else {
        console.log(stderr)
      }
      console.log('--- End STDERR ---')
    }

    // Check for output files
    console.log('Checking for output files...')
    const outputFiles = [
      'signals_for_tradingview.csv',
      'portfolio_vs_qqq.csv',
      'lstm_preds.csv',
      join('public', 'portfolio.json'),
      join('public', 'lstm_preds.json'),
    ]

    const fileStatus: Record<string, boolean> = {}
    for (const file of outputFiles) {
      const fullPath = join(process.cwd(), file)
      const exists = existsSync(fullPath)
      fileStatus[file] = exists
      console.log(`  ${exists ? '✓' : '✗'} ${file}`)
    }

    // Determine success
    const hasErrors = stderr && !stderr.includes('WARNING') && !stderr.includes('⚠')
    const hasLstmOutput = fileStatus['lstm_preds.csv'] || fileStatus[join('public', 'lstm_preds.json')]

    if (hasErrors && !hasLstmOutput) {
      console.error('Pipeline execution had errors')
      return NextResponse.json(
        {
          success: false,
          error: 'Pipeline execution completed with errors',
          stderr: stderr,
          stdout: stdout,
          fileStatus,
          executionTime: `${executionTime}s`
        },
        { status: 500 }
      )
    }

    console.log('✓ Pipeline completed successfully')
    return NextResponse.json({
      success: true,
      message: 'Pipeline executed successfully',
      output: stdout,
      stderr: stderr || null,
      fileStatus,
      executionTime: `${executionTime}s`,
      parameters: {
        top_k,
        train_end_date: trainStr,
        test_end_date: testStr
      }
    })
  } catch (error: any) {
    const executionTime = ((Date.now() - startTime) / 1000).toFixed(2)
    console.error('='.repeat(70))
    console.error('Pipeline API Error:')
    console.error(`  Error: ${error.message}`)
    console.error(`  Type: ${error.constructor.name}`)
    console.error(`  Execution time: ${executionTime}s`)
    
    if (error.stack) {
      console.error('Stack trace:')
      console.error(error.stack)
    }
    
    if (error.code) {
      console.error(`  Error code: ${error.code}`)
    }
    
    if (error.signal) {
      console.error(`  Signal: ${error.signal}`)
    }
    
    console.error('='.repeat(70))

    return NextResponse.json(
      {
        success: false,
        error: 'Failed to run pipeline',
        message: error.message,
        code: error.code || 'UNKNOWN',
        signal: error.signal || null,
        executionTime: `${executionTime}s`,
        details: error.stack || error.toString()
      },
      { status: 500 }
    )
  }
}

